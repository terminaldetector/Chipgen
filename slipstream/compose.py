"""Slipstream, an original Mega Drive techno score. No input samples."""
from pathlib import Path
NAMES = 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()
H, X = '...', '==='


def n(p, v, fx=''):
    return NAMES[p%12]+str(p//12-1)+':'+str(v)+fx


# Four-bar call, descending answer, shortened last statement.
theme = [
    [(0,72),(6,75),(9,74),(12,67)],
    [(0,68),(11,70),(14,72)],
    [(0,79),(4,77),(7,75),(10,74),(13,70)],
    [(0,67),(8,62),(12,65)],
    [(0,63),(3,67),(6,72),(10,75)],
    [(0,74),(7,70),(10,67),(14,65)],
    [(0,68),(6,72),(8,77),(13,75)],
    [(0,74),(9,71),(12,67),(15,71)]]
forms = ['wake','impact','gates','signal','orbit','piston','morse','fracture',
         'submerge','riser','surge','return','exit']
lines = ['title Slipstream','ticks 256','bpm 160','lpb 4','inst fm0 deep_bass',
         'inst fm1 brass','inst fm2 fm_stab','inst fm3 e_piano',
         'pan fm2 L','pan fm3 R','cols fm0 fm1 fm2 fm3 dac noise']
order = []
for s,name in enumerate(forms):
    order.append(name)
    lines += ['pattern '+name]
    bars = 4 if not s else 8
    for b in range(bars):
        shift = 2 if s in (10,11) else 0
        base = [36,32,39,34,36,31,41,31][b] if s in (3,4,8,11) else [36,36,36,34,36,36,32,31][b]
        base += shift
        tri = 4 if base-shift in (32,34,39) or b==7 else 3
        phrase = dict(theme[b])
        if s==11:
            phrase = {i: p+(12 if p<67 else 0) for i,p in theme[b]}
        punches = [(0,7,10),(2,5,12),(0,3,6,11),(0,10,13)][b%4]
        for t in range(16):
            bass,lead,stab,echo,drum = [H]*5
            if t==0:
                bass,lead,stab,echo = [X]*4
            # Explicit pitch prevents a latched portamento from detuning
            # later sections. Reset each channel before the next downbeat.
            if s==0 and t<=12:
                for channel,step in ((1,-85),(2,46),(3,-64)):
                    lines.append(f'pitch fm{channel} {step*t if t<12 else 0}')
            if s==9 and t<=12:
                lines.append(f'pitch fm3 {28*t if t<12 else 0}')
            if s==0:
                if t==0:
                    lead = n(72+b*3,67,'/424')
                    stab = n(43+b*3,74)
                    echo = n(79+b*3,53)
                if t==12:
                    lead=stab=echo=X
                if b and t%(4 if b==1 else 2 if b==2 else 1)==0:
                    drum='snare:'+str(round(.14+.15*b+.018*t,2))
            else:
                if s in (3,8):
                    if t==0:
                        bass=n(base,88)
                        stab=n(base+24+tri,54)
                elif t in (2,6,10,14) or (s in (5,7,10) and t in (3,9,15)):
                    bass=n(base+(12 if t in (3,14) else 7 if t==9 else 0),93 if t%4==2 else 66)
                elif t%4==0:
                    bass=X
                if s in (3,4,8,11):
                    if t in phrase:
                        lead=n(phrase[t]+shift-(12 if s==8 else 0),72,'/445' if t==0 else '')
                    if t-3 in phrase:
                        echo=n(phrase[t-3]+shift,45)
                    if s in (4,11) and t in (2,6,10,14):
                        stab=n(base+24+[0,tri,7,tri][t//4],58)
                elif s in (6,7,10):
                    pattern = (0,2,5,8,10,13) if not b%2 else (1,4,7,9,12,15)
                    if t in pattern:
                        j=pattern.index(t)
                        p = base+24+[7,12,tri,10,7,12][j]
                        lead=n(p,60)
                        stab=n(p-12,63)
                    elif t-1 in pattern:
                        lead=stab=X
                    if t in (3,6,11,14):
                        echo=n(base+36+(tri if t==6 else 0),54)
                elif s==9:
                    if t%2==0:
                        lead=n(48+2*b+[0,7,3,12][t//2%4],52+3*b)
                    if t==0:
                        echo=n(60+b,52)
                elif s!=1 or b>=4:
                    if t in punches:
                        lead=n(base+24+tri,68)
                        stab=n(base+24,78)
                        echo=n(base+31,61)
                    if t-2 in punches:
                        lead=stab=echo=X
                if s not in (3,8) and not (s==9 and b<4):
                    if t%4==0:
                        drum='kick:1'
                    elif t%4==2:
                        drum='hat_open:0.43' if s!=1 else 'hat:0.32'
                    if t in (5,13) and s not in (1,5,9):
                        drum='clap:0.46'
                    if s in (1,5,7,10) and t in ((3,7,11,14) if b%2 else (6,9,15)):
                        drum=['tom@G-2:0.64','rim:0.54','tom@D-3:0.71'][t%3]
                    if b%4==3 and t>=12:
                        drum=['kick:1','snare:0.45','snare:0.68','tom@A-2:0.86'][t-12]
                if s==9 and t%(2 if b<6 else 1)==0:
                    drum='snare:'+str(round(.14+.078*b+.009*t,2))
                if s in (2,7,9) and b==7 and t>=10:
                    bass=lead=stab=echo=X
                    drum=H
                if s==12 and b>=4:
                    if b==4 and not t:
                        bass=n(36,105)
                        lead=n(72,77,'/433')
                        stab=n(51,67)
                        echo=n(67,66)
                        drum='kick:1'
                    else:
                        bass=lead=stab=echo=drum=H
                        if b in (5,6) and t in (0,6,12):
                            echo=n(72 if t==0 else 67,62-(b-5)*20-t)
                        if b==5 and not t:
                            bass=lead=stab=X
                        if b==7 and t==6:
                            echo=X
            noise=X
            if s in (1,2,4,5,6,7,10,11) and t in (4,12):
                noise='w1:10'
            if s in (2,4,5,6,7,10,11) and t in (2,6,10,14):
                noise='w0:12'
            if s in (2,7) and b==7 and t>=10:
                noise=X
            if s in (1,5,7,10) and t in (1,7,10,15) and not (s==7 and b==7 and t>=10):
                bass=n(base+(12 if t in (7,15) else 0),86)
            if s==5 and t in (0,4,8,12):
                lead=X
            if s in (1,2,5,7,10) and t==4:
                drum='snare@A-2:0.79'
            if s in (4,6,11) and t==12:
                drum='snare:0.76'
            lines.append(' '.join([bass,lead,stab,echo,drum,noise]))
lines += ['order '+' '.join(order),'end']
Path(__file__).with_name('Slipstream.trk').write_text('\n'.join(lines)+'\n')
