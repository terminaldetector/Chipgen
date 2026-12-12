"""Compare full renders with Chipgen's Essentia plugin. No audio is sent over the network."""
from pathlib import Path
import argparse
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from agentic import hearing

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="WAV masters or references")
    parser.add_argument("--timbre", action="store_true", help="also measure spectral features")
    args = parser.parse_args()
    for file in args.files:
        result = {"file": file}
        tools = [hearing.inspect_audio]
        if args.timbre:
            tools.append(hearing.analyze_timbre)
        for tool in tools:
            data = tool(file)
            if data.get("status") != "ok":
                raise SystemExit(json.dumps(data, ensure_ascii=False))
            result[tool.__name__] = data["observations"]["measured"]
        print(json.dumps(result, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
