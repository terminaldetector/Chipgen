"""Measure the number of FM attacks surviving VGM to TRK conversion."""
import argparse
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'python'))
import vgm_transcribe as vt

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('vgm')
args = parser.parse_args()
notes, info = vt.transcribe(args.vgm)
grid = vt.infer_grid(notes)
if not grid[0]:
    parser.error('Not enough onsets to infer a grid')
text = vt.to_tracker(notes, info, grid)
fm = [n for n in notes if n.kind == 'on' and n.channel.startswith('fm')]
slots = {(n.channel, round(n.time / grid[0])) for n in fm}
count = 0
for line in text.splitlines():
    cells = line.split()
    if not cells:
        continue
    if cells[0] == 'cols':
        indices = [i for i,ch in enumerate(cells[1:]) if ch.startswith('fm')]
    elif re.match(r'^(?:[A-G][#-]\d|\.\.\.|===)', cells[0]):
        count += sum(bool(re.match(r'[A-G][#-]\d', cells[i])) for i in indices)
print(f'{1000*grid[0]:.2f} ms/row, onset coverage {grid[3]:.1%}')
print(f'FM attacks {len(fm)}, unique cells {len(slots)}, exported {count}')
