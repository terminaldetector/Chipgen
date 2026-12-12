"""Regenerate the three scores with Python 3 from the repository root."""
from pathlib import Path
out = Path(__file__).parent
names = 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()
def note(n):
    return names[n%12]+str(n//12-1)
hold='...'
off='==='
# Scale degrees, onset within a 16-row measure. Each entry spans a call or answer.
hooks=[
[[0,4,7,8,7,4,2],[0,2,4,6,7,6,4],[5,7,9,8,7,4,3],[4,3,2,1,-1,0,2]],
[[0,0,4,3,0,1,0,-1],[4,7,6,4,3,4,1,0],[5,4,2,0,5,6,7,9],[8,7,4,2,3,1,-1,0]],
[[4,6,8,9,7],[6,4,2,3,4],[0,2,4,7,6],[5,4,1,-1,0]]]
grids=[[0,3,4,7,10,12,14],[0,2,3,6,8,9,11,14],[0,3,7,10,14]]
forms=['iAABACDDABXF','iAABCDABEDXF','iAABCDDBXF']
changes=[
[[0,5,2,6],[0,5,3,6],[5,6,0,2],[3,1,5,4],[2,6,3,4]],
[[0,0,1,4],[0,1,5,4],[3,0,6,1],[0,2,1,5],[5,3,1,4]],
[[0,5,2,3],[0,5,2,6],[3,5,0,6],[5,1,3,0],[2,4,5,3]]]
for k,title in enumerate(['Rain Relay','Ferric Run','Bathysphere']):
    tracker=k==2
    if tracker:
        kit=Path('schism-chipgen/demos/glass_engine.sch').read_text().split('smp kick',1)[1].split('chan 1 ',1)[0]
        lines=['title Bathysphere','tempo 126','channels 12','sep 100','smp kick'+kit]
        lines += [f'chan {i} pan={p}' for i,p in enumerate([32,32,46,24,12,51,32,29,52,16,42,21],1)]
    else:
        lines=['title '+title,'ticks 240','bpm 150','lpb 4']
        lines+=['cols nes0 nes1 nes2 nes3 nes4','nes duty nes0 1','nes duty nes1 2'] if not k else [
        'inst fm0 bass_resonant_bass','inst fm1 synth_perfect_saw_wave','inst fm2 strings_pad','inst fm3 strings_pad','inst fm4 guitar_distorted_guitar_1','pan fm2 L','pan fm3 R','pan fm4 L','cols fm0 fm1 fm2 fm3 fm4 psg0 dac']
    order=[]
    for s,part in enumerate(forms[k]):
        quiet=part in 'iC' or (part=='F' and k==2)
        peak=part in 'EX' or s==7
        key=[62,64,57][k]+(2 if part=='X' else 0)
        def pitch(d):
            return key+12*(d//7)+[0,2,3,5,7,8,10][d%7]
        for b in range(8):
            if b%4==0:
                order.append(f'{part}{s}_{b//4}')
                lines.append('pattern '+order[-1]+(' rows 64' if tracker else ''))
            root=changes[k]['iABCD'.find(part) if part in 'iABCD' else (2 if part=='E' else 1)][b%4]
            if b==7:root=4 if s%2 else 6
            final=part=='F' and b>=6
            if final:root=0
            chord=[pitch(root+i) for i in (0,2,4,6)]
            bass=chord[0]-24
            motif=hooks[k][(b+(2 if part in 'BD' else 0))%4]
            melody={}
            for j,(t,d) in enumerate(zip(grids[k],motif)):
                if quiet and j%2:continue
                if b>=4 and j>=len(motif)-2:d+=2 if b<7 else -1
                if part=='D':d=6-d
                if s==2 and j==1:t+=1
                if part=='B':d+=2
                if b==7 and j==len(motif)-1:d=-1
                if not (part=='i' and b<4):melody[t]=pitch(d)+(12 if peak or tracker or k==1 or (b%4==2 and not quiet) else 0)
            if final:melody={0:key+12} if b==6 else {}
            for t in range(16):
                cut=final and b==7 and t==1
                fill=b%4==3 and t>=12 and not final
                kick=t in [[0,6,10],[0,3,7,8,11],[0,7,10]][k] or (t==14 and b%2==0 and not quiet)
                sn=t in (4,12) if not quiet else t==8
                hat=(t%2==0 and (not quiet or t%4==2)) or (peak and t%4==3)
                if part=='D':kick=t in (0,5,9,11+b%3)
                if part=='C' and b<4:kick=sn=hat=False
                if part=='i' and b<2 or final and (b==7 or t):kick=sn=hat=False
                hit='tom:0.44' if fill and (b==7 or t%2==0) else 'snare:0.56' if sn else 'kick:0.71' if kick else 'hat_open:0.20' if hat and t==14 else 'hat:0.17' if hat else hold
                arp=chord[[0,2,1,3,2,1,0,1][(t//2+b)%8]]
                low=bass+(12 if t in (3,10,14) else 7 if t==6 else 0)
                attacks=[0,8] if quiet else [[0,3,6,8,10,14],[0,2,3,6,8,10,11,14],[0,6,10]][k]
                if final:attacks=[] if b==7 else [0]
                lead=melody.get(t)
                if tracker:
                    def cell(n=None,i=1,v=50,fx='...'):
                        return f'{note(n)} {i:02} v{v:02} {fx}' if n else '... .. ... ...'
                    row=[cell(36 if kick else None,1,62),cell(38 if sn or fill and t%2==0 else None,1,54 if sn else 26),cell((46 if t==14 else 42) if hat else None,1,23+t%4*5),cell(low if t in attacks else None,2,54)]
                    row += [cell(n if t==0 and not(final and b==7) else None,3,34) for n in chord[:3]]
                    row += [cell(lead,5 if quiet or part=='B' else 4,42 if not peak else 50),cell(melody.get(t-3),5,17),cell(arp+12 if t%4==2 and not final else None,6,32),cell(chord[3] if t==0 and not final else None,3,24),cell(60 if b==7 and t==8 and not final else None,7,25)]
                    if final and b==7 and t==12:row=['^^^ .. ... ...']*12
                    elif cut:row=['... .. ... ...']*3+['^^^ .. ... ...']*8+['... .. ... ...']
                    lines.append(' | '.join(row))
                    continue
                l=note(lead)+(':85' if k else ':98')+('/434' if t==0 and not final else '') if lead else hold
                base=note(low)+(':93' if k else '') if t in attacks else off if t in (5,13) and not final else hold
                if not k:
                    if not s and not b and not t:hit='kick:0.55'
                    echo=note(melody[t-2])+':39' if t-2 in melody else note(arp+12)+':33' if not t%2 and not final else hold
                    noise='5:49' if sn else '2:27' if hat else off if t%2 else hold
                    row=[l,echo,base,noise,hit]
                else:
                    pad=[note(n)+':54' if t==0 and not(final and b==7) else hold for n in chord[1:3]]
                    stab=note(chord[0]-12)+':75' if t in (0,3,8,11) and not quiet and not final else off if t in (2,5,10,13) else hold
                    row=[base,l,*pad,stab,note(arp if arp>68 else arp+12)+':12' if t%2==0 and not final else off if t%2 else hold,hit]
                if cut:row=[off]*(len(row)-1)+[hold]
                lines.append(' '.join(row))
            if tracker and b%4==3:lines.append('end')
    lines.append('order '+' '.join(order))
    if not tracker:lines.append('end')
    (out/(title.replace(' ','')+('.sch' if tracker else '.trk'))).write_text('\n'.join(lines)+'\n')
