"""Play a short-header Genesis VGM or VGZ without misreading music as OPL metadata."""
import argparse
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import vgm
import vgm_player
import wavio


def expand_header(raw):
    """Preserve the command stream while moving it past optional chip fields."""
    header = vgm.read_header(raw)
    start = header["data_offset"]
    if start >= 0x54:
        return raw
    if start < 0x40 or start >= len(raw):
        raise ValueError("Invalid data offset")
    padding = 0x100 - start
    result = bytearray(raw[:start]) + bytes(padding) + raw[start:]
    for pos in (0x04, 0x14, 0x1C):
        relative = struct.unpack_from("<I", raw, pos)[0]
        if relative:
            struct.pack_into("<I", result, pos, relative + padding)
    struct.pack_into("<I", result, 0x34, 0x100 - 0x34)
    return bytes(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("wav")
    args = parser.parse_args()
    if Path(args.wav).exists():
        parser.error("Choose a new output path")
    data = expand_header(vgm_player.load(args.source))
    wavio.write(args.wav, vgm_player.render(data))
