"""Measure the number of FM attacks surviving VGM to TRK conversion."""
import argparse
from pathlib import Path
from collections import defaultdict
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'python'))
import vgm_transcribe as vt
import tracker
import events

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('vgm')
args = parser.parse_args()
notes, info = vt.transcribe(args.vgm)
grid = vt.infer_grid(notes)
if not grid[0]:
    parser.error('Not enough onsets to infer a grid')
text = vt.to_tracker(notes, info, grid)
fm = [n for n in notes if n.kind == 'on' and n.channel.startswith('fm')]
split = vt.export_subdivision(notes, grid[0])
slots = {(n.channel, round(n.time / (grid[0]/split))) for n in fm}
decoded, meta = tracker.loads(text)
before, after = defaultdict(list), defaultdict(list)
for note in fm:
    before[int(note.channel[2:])].append((note.note, note.octave))
for event in decoded:
    if isinstance(event, events.FMNoteOn):
        after[event.channel].append((event.note, event.octave))
count = sum(map(len, after.values()))
seconds = sum(e.ticks for e in decoded if isinstance(e, events.Wait)) / meta.ticks_per_second
print(f'Pitch sequence equal per channel: {before == after}')
print(f'VGM {info["duration"]:.3f}s, TRK {seconds:.3f}s')
print(f'{1000*grid[0]:.2f} ms/base row, split x{split}, onset coverage {grid[3]:.1%}')
print(f'FM attacks {len(fm)}, unique cells {len(slots)}, exported {count}')
