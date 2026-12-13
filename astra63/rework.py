"""Second arrangements of two Astra scores. No reference audio is required."""
from pathlib import Path

root = Path(__file__).resolve().parent
names = 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()


def note(n):
    return names[n % 12] + str(n // 12 - 1)


def genesis():
    lines = []
    row = -1
    for line in (root / 'FerricRun.trk').read_text().splitlines():
        line = line.replace('title Ferric Run', 'title Ferric Run - Night Shift')
        line = line.replace('fm2 strings_pad', 'fm2 metal_stab').replace('fm3 strings_pad', 'fm3 pluck_guitar')
        line = line.replace('fm0 bass_resonant_bass','fm0 deep_bass').replace('fm1 synth_perfect_saw_wave','fm1 brass')
        if line.startswith('pattern '):
            lines.append(line)
            # Alternate the guitar with its answering riff.
            lines.append('pan fm4 ' + ('R' if line.endswith('_1') else 'L'))
            continue
        cells = line.split()
        if len(cells) != 7:
            lines.append(line)
            continue
        row += 1
        section, pos = divmod(row, 128)
        bar, t = divmod(pos, 16)
        final = section == 11 and bar >= 6
        if not t:
            third, fifth = [names.index(x[:2]) + 12 * (int(x[2]) + 1)
                            if x != '...' else 60 for x in cells[2:4]]
        if ':' in cells[1]:
            lead = cells[1]
            octave = int(lead[2]) - (0 if section == 10 and bar >= 6 else 1)
            cells[1] = lead[:2]+str(octave)+lead[3:].replace(':85',':77')
        cells[0] = cells[0].replace(':93',':101')
        cells[4] = cells[4].replace(':75',':63')
        cells[6] = cells[6].replace('kick:0.71','kick:0.97').replace('snare:0.56','snare:0.93')
        if final:
            if pos == 96: cells[5] = '==='
            line = ' '.join(cells)
            lines.append(line)
            continue
        sparse = section in (0, 4, 9)
        dark = section in (5, 8, 9)
        # A syncopated brass and metal answer, then a descending FM ostinato.
        rhythm = (0, 6, 11) if bar % 2 else (0, 3, 7, 10, 14)
        if sparse:
            rhythm = (0, 10)
        if t in rhythm:
            cells[2] = note(third - 12) + (':53' if t == 0 else ':43')
        else:
            cells[2] = '===' if t-1 in rhythm else '...'
        steps = (0, -12, -5, 0, -7, -12, 0, -5) if dark else (0, -12, 0, -12, 0, 0, -12, 0)
        cells[3] = note(fifth + steps[(t//2 + bar) % 8]) + (':50' if t % 4 else ':55') if t % (4 if sparse else 2) == 0 else '...'
        cells[5] = '===' if t == 0 else '...'
        if dark and pos < 64:
            # Give the FM figure a solo, with low octave guitar replies.
            cells[1] = '===' if pos == 0 else '...'
            cells[4] = note(fifth-24)+':88' if t in (0, 2, 6, 9, 11, 14) else '===' if t%2 else '...'
        if section in (3, 7, 10) and t in (3, 7, 11, 15):
            cells[5] = note(min(80, third+12))+':13'
        if t in (4, 8, 12):
            cells[5] = '==='
        if section in (1,2,6,8,10) and t in (4,12):
            cells[6] = 'snare@B-2:0.94'
        if section in (2,5,8) and t in (0,6,8,14):
            cells[6] = 'kick:0.96'
        if section in (1,2,6,10) and t in (5,13):
            cells[1] = '==='
        if section == 8 and bar < 4:
            cells[3] = '===' if t == 0 else '...'
        if cells[6].startswith('hat') and (dark or t%4 == 0):
            cells[6] = '...'
        if bar in (3, 7) and t >= 12 and section != 4:
            cells[6] = ['snare:0.55', 'tom@G-3:0.32', 'tom@E-3:0.43', 'tom@A-2:0.53'][t-12]
        lines.append(' '.join(cells))
    assert row == 1535
    (root/'NightShift.trk').write_text('\n'.join(lines)+'\n')


def tracker():
    empty = '... .. ... ...'
    def cell(n, inst, vol, fx='...'):
        return f'{note(n)} {inst:02} v{vol:02} {fx}'
    def pitch(degree):
        return 57 + 12*(degree//7) + [0,2,3,5,7,8,10][degree%7]
    lines = []
    row = -1
    for line in (root/'Bathysphere.sch').read_text().splitlines():
        line = line.replace('title Bathysphere', 'title Bathysphere - Low Orbit').replace('channels 12','channels 16')
        if line.startswith('smp snare'):
            line = line.replace('len=0.30 vol=64', 'len=0.17 vol=48')
        if line.startswith('inst 7 '):
            line = line.replace('vol=36', 'vol=12')
        if line.startswith('inst 2 '):
            line = line.replace('res=60', 'res=23').replace('2:54','2:38')
        if line.startswith('inst 3 '):
            line = line.replace('fade=36','fade=75').replace('vol=36','vol=27')
        if line.startswith('smp hat') or line.startswith('smp ohat'):
            line = line.replace('vol=48','vol=27').replace('vol=46','vol=23')
        if line.startswith('chan 1 '):
            lines += ['inst 8 name=Horizon wave=triangle oct=2-7 nna=cut venv=0:0,4:64,28:42s,56:0 fade=85 vol=56 gain=90 vib=22/4/22/sine',
                      'inst 9 name=Wake wave=pluck root=C-5 len=1.8 damp=0.998 nna=cont vol=36 gain=83',
                      'chan 13 pan=34','chan 14 pan=10','chan 15 pan=54','chan 16 pan=40']
        if ' | ' not in line:
            lines.append(line)
            continue
        row += 1
        section, pos = divmod(row,128)
        bar,t = divmod(pos,16)
        c = line.split(' | ') + [empty]*4
        if section == 9 and bar >= 6:
            if not t:
                c[12:] = ['^^^ .. ... ...']*4
        else:
            # Different phrase lengths let the answering line cross the bar.
            motif = [[4,6,7,9,8],[7,4,2,3,4],[5,7,10,9,7],[6,4,1,2,0]][bar%4]
            if section in (3,4,7):
                motif = [9-i for i in motif]
            tones = [pitch(d+(7 if section in (5,8) and bar>=4 else 0)) for d in motif]
            if section in (2,3,4,6,7,8):
                c[7] = '^^^ .. ... ...' if pos == 0 else empty
                c[8] = empty
                for j,onset in enumerate((0,5,8,11,14)):
                    if t == onset:
                        c[12] = cell(tones[j],8,(48 if j==0 else 39) if tones[j]>78 else (58 if j==0 else 50),'G08' if j in (1,3) else '...')
                    if t == onset+3:
                        c[13] = cell(tones[j],9,24,'D03')
                    if t == onset+5:
                        c[14] = cell(tones[j],9,14,'D02')
                if t in (3,7,10,13):
                    c[12] = '... .. ... D02'
            elif pos == 0:
                c[12] = '=== .. ... ...'
            if section in (3,5,6,8):
                if t in (3,9,15):
                    c[15] = cell(38,1,19 if t!=15 else 28,'Q03' if bar%2 and t==15 else '...')
                if t in (6,11) and bar%2:
                    c[0] = cell(36,1,48)
                if t in (2,10):
                    c[2] = cell(46,1,21,'D03')
            if section in (3,6) and bar%2==1:
                # Let long notes breathe between the faster responses.
                if t == 0:
                    c[12] = cell(tones[0],8,52)
                elif t == 9:
                    c[12] = cell(tones[3],8,50,'G04')
                elif t == 14:
                    c[12] = '=== .. ... ...'
                else:
                    c[12] = empty
                c[13] = c[14] = empty
            if section in (0,4,9) and t%4:
                c[2] = empty
            if section==4:
                c[:3] = [empty]*3
                if bar<4:
                    c[3] = '^^^ .. ... ...' if pos==0 else empty
            if section==9 and t==12:
                for i in (4,5,6,10):
                    c[i]='... .. ... D03'
        lines.append(' | '.join(c))
    assert row==1279
    (root/'LowOrbit.sch').write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    genesis()
    tracker()
