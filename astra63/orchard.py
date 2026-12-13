"""Sunlit Orchard • original 6/8 Mega Drive field theme, dotted pulse 64."""
from pathlib import Path
def note(m,v):
    return 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()[m%12]+str(m//12-1)+':'+str(v)
blank='...'
stop='==='
lines=['title Sunlit Orchard','ticks 192','bpm 96','lpb 4','inst fm0 deep_bass','inst fm1 bell_pluck','inst fm2 pluck_guitar','inst fm3 strings','inst fm4 organ','pan fm1 R','pan fm2 L','pan fm3 R','cols fm0 fm1 fm2 fm3 fm4 psg0 dac']
themes={
'A':[[2,4,7,6,4],[3,2,1,0,1],[2,0,-2,0,2],[1,4,3,2,1],[0,2,5,7,8],[7,6,4,2,0],[1,3,4,6,5],[4,1,0,-1,0]],
'B':[[5,7,9,8,7],[6,5,4,2,4],[3,5,7,5,3],[2,4,6,7,8],[9,7,5,3,5],[4,6,7,9,11],[10,8,6,4,3],[4,3,1,-1,1]],
'C':[[0,-2,0,2,4],[5,4,2,3,1],[0,1,2,4,6],[7,4,2,1,-1],[0,2,4,5,7],[8,6,4,2,4],[3,1,-1,1,3],[4,6,7,8,9]]}
order=[]
for s,p in enumerate('I A A B C B D A X O'.split()):
    kind={'I':'A','D':'C','X':'B','O':'A'}.get(p,p)
    order.append(p+str(s))
    lines.append('pattern '+order[-1])
    def pitch(d):
        return (67 if s!=8 else 69)+12*(d//7)+[0,2,4,5,7,9,11][d%7]
    for b,phrase in enumerate(themes[kind]):
        root={'A':[0,3,5,4,3,2,1,4],'B':[5,2,3,0,1,5,3,4],'C':[5,3,0,2,5,3,1,4]}[kind][b]
        last=s==9 and b>=6
        if last:root=0
        hush=p in 'ID' or p=='O' and b>=4
        grid=([0,2,4,6,10],[0,3,4,8,10],[0,4,6,8,9])[(s+b)%3]
        tune={t:pitch(d) for j,(t,d) in enumerate(zip(grid,phrase)) if not hush or j%2==0}
        if s==0 and b<4 or s==6 and b<2:tune={}
        if last:tune={0:pitch(7)} if b==6 else {}
        for t in range(12):
            bass=pitch(root)-24
            if bass>49:bass-=12
            low=note(bass+(7 if t==6 else 12 if t else 0),109 if t==0 else 96) if t in (0,6,10) else stop if t in (5,9) else blank
            chime=note(tune[t-2]+12,30) if t-2 in tune and t%3!=0 else blank
            keys=note(pitch(root+[0,2,4,6,4,2][t//2])-12,58 if t%6==0 else 48) if t%2==0 else blank
            strings=note(pitch(root+2)-12,48) if t==0 and s else blank
            lead=note(tune[t],82 if not hush else 68)+('/424' if t==0 else '') if t in tune else blank
            bird=note(pitch(phrase[0]-2),12) if t==6 and p in 'BX' else stop if t==10 else blank
            drum={0:'kick:0.44',4:'hat:0.10',6:'rim:0.35',8:'hat:0.12',10:'hat:0.12'}.get(t,blank)
            if b%4==3 and t>=8:drum={8:'tom:0.27',10:'rim:0.28',11:'tom:0.23'}.get(t,blank)
            if b%2 and t==5:drum='kick:0.26'
            if hush:drum=blank
            row=[low,chime,keys,strings,lead,bird,drum]
            if last and (b==7 or t>0):row=([stop]*6 if b==7 and t==0 else [blank]*6)+[blank]
            lines.append(' '.join(row))
lines+=['order '+' '.join(order),'end']
Path(__file__).with_name('SunlitOrchard.trk').write_text('\n'.join(lines)+'\n')
