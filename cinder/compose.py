"""Cinder Spire. Six FM voices, PSG noise. All pitches in MIDI units."""
from pathlib import Path

PITCH = 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()
OFF, HOLD = '===', '...'


def tone(p, velocity):
    return PITCH[p%12] + str(p//12-1) + ':' + str(velocity)


# Each bar has a bass root and a third. The bass takes inversions independently.
changes = {
    'I':'f f d e f a b c',
    'A':'f e d c b a g c',
    'B':'d e a f d b g c',
    'C':'a e f c d a b c',
    'D':'b f g c b d e c',
    'Z':'d e f a b c f f',
}
roots = dict(f=(41,3), e=(39,4), d=(37,4), c=(36,4), b=(34,3), a=(32,4), g=(43,3))
# F minor. The cadential leading tone is E natural.
hook = [
 [72,77,75,72,68,70,72], [79,77,75,70,67,70,75],
 [77,73,68,65,68,73,75], [76,72,67,64,67,70,72],
 [73,77,82,80,77,73,70], [72,75,80,79,75,72,68],
 [70,74,77,79,77,74,70], [76,79,82,79,76,72,67]]
sky = [
 [80,77,73,75,77,80,84], [82,79,75,70,75,79,82],
 [84,82,80,75,72,68,72], [77,80,84,87,84,80,77],
 [85,84,80,77,73,68,73], [82,80,77,73,70,73,77],
 [79,77,74,70,67,70,74], [76,77,79,82,84,79,76]]
hymn = [
 [72,75,80,79], [75,70,67,70], [68,72,77,80], [79,76,72,67],
 [68,73,77,75], [72,68,63,68], [70,73,77,82], [79,76,72,76]]
form = 'IAABCCDBADBZ'
lines = ['title Cinder Spire','ticks 240','bpm 150','lpb 4',
         'inst fm0 deep_bass','inst fm1 bass','inst fm2 brass',
         'inst fm3 pluck_guitar','inst fm4 e_piano','inst fm5 square_lead',
         'pan fm3 L','pan fm4 R','cols fm0 fm1 fm2 fm3 fm4 fm5 noise']
order = []
history = {}
for s, part in enumerate(form):
    order.append(part+str(s))
    lines.append('pattern '+order[-1])
    shift = 2 if s>=10 else 0
    for b,key in enumerate(changes[part].split()):
        base, third = roots[key]
        bass = base+shift
        centre = bass+24 if bass<39 else bass+12
        chord = [centre, centre+third, centre+7, centre+12, centre+12+third]
        run = [chord[i] for i in (2,1,3,2,4,3,1,0)]
        if b%2:
            run.reverse()
        phrase = (sky if part=='B' else hymn if part=='C' else hook)[b]
        grid = [(0,2,5,6,8,11,14),(0,3,4,7,10,12,15),(0,4,6,8,10,13,14)][(b+s)%3]
        if part=='C':
            grid = (0,6,9,14) if s==4 else (0,3,8,12)
        if part=='D':
            phrase,grid = run,range(0,16,2)
        if part=='I':
            phrase,grid = [p+12 if p<69 else p for p in run],range(0,16,2)
        if part=='Z':
            phrase = [[80,77,73],[75,79,82],[84,80,77],[75,72,68],
                      [70,73,77],[76,79,84],[77,72,68],[77]][b]
            grid = (0,6,12)
        melody = dict(zip(grid,phrase))
        for t in range(16):
            i = 128*s+16*b+t
            low,hit,lead,left,right,answer,noise = [HOLD]*7
            soft = (s==0 and b<4) or s==4
            end = part=='Z' and b>=6
            if t in ((0,8) if soft else (0,3,6,8,10,13) if b%2 else (0,2,5,8,11,14)):
                low = tone(bass+(12 if t in (3,10,14) else 7 if t==6 else 0),99)
            elif t in (4,7,12,15):
                low = OFF
            if not soft:
                if t in (0,8,6 if b%2 else 11) or (part=='D' and t in (3,14)):
                    hit = 'A-2:125/2FF/A0F'
                elif t in (4,12):
                    hit,noise = 'G-3:99/2F0/A0F','w1:10'
                elif t%2==0:
                    noise='w0:14'
                if t%2:
                    noise=OFF
                if t in (2,5,10,13) and hit==HOLD:
                    hit=OFF
                if b%4==3 and t>=12:
                    hit=tone([55,52,48,43][t-12],114)+'/2D0'
                    noise='w1:10' if t%2==0 else OFF
            if t in melody:
                p = melody[t] + (0 if part in 'DI' else shift)
                history[i] = p
                lead = tone(p,70 if part=='I' else 76) + ('/424' if t==0 and part!='I' else '')
            if part=='I' or s in (2,8):
                # Echo the actual note onsets across bar lines.
                if i-1 in history:
                    left=tone(history[i-1],49)
                if i-3 in history:
                    right=tone(history[i-3],40)
                if t in (0,8) and b>=4:
                    answer=tone(chord[1],52)
            else:
                if t%2==0:
                    left=tone(run[t//2],60)
                if t in (0,8):
                    right=tone(chord[1 if t==0 else 2],68)
                if part=='B' and t in melody:
                    answer=tone(max(x for x in chord+[centre-5] if x<=p-3),58)
                elif part=='D' and t%4==0:
                    answer=tone(chord[3]+(third if t==8 else 0),69)
                elif t-2 in melody:
                    answer=tone(melody[t-2]+shift-12,49)
            if s in (2,8) and t in (3,7,11,15):
                lead = OFF
            if s==7 and b in (0,2,4,6):
                # The reprise opens with a sustained note against broken chords.
                lead = tone(phrase[0]-12,82)+'/435' if t==0 else (
                    tone(phrase[4],75) if t==10 else HOLD)
            if s==10 and b in (2,3,6):
                # Contrary motion in the last refrain.
                j = t//2
                if t%2==0:
                    lead = tone(run[7-j]+12,74)
                    answer = tone(run[j],55)
                else:
                    lead = answer = HOLD
            if s==9 and b in (2,3,6) and t in (3,6,9,11,14):
                hit = tone([43,50,48,43,38][(3,6,9,11,14).index(t)],112)+'/2BB'
            if s in (1,5,7) and b%2 and t>=8:
                lead = OFF if t==8 else HOLD
                answer = tone(melody[t],79) if t in melody else HOLD
            if s==9 and b==7 and t>=10:
                low,hit,lead,left,right,answer,noise=[OFF]*7
            if end:
                low,hit,left,right,answer,noise=[HOLD]*6
                if t==0:
                    low,hit,left,right,answer,noise=(tone(bass,110),'A-2:127/2FF',tone(chord[2],70),
                                                    tone(chord[1],74),tone(chord[3],61),'w1:9')
                if t==2:
                    hit=noise=OFF
                if b==7 and t>=8:
                    low,hit,lead,left,right,answer,noise=[OFF]*7
            lines.append(' '.join([low,hit,lead,left,right,answer,noise]))
lines.extend(['order '+' '.join(order),'end'])
Path(__file__).with_name('CinderSpire.trk').write_text('\n'.join(lines)+'\n')
