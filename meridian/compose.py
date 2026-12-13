"""Ash Meridian, 104 bars at 160 bpm. Run from the project root."""
from pathlib import Path

names = 'C- C# D- D# E- F- F# G- G# A- A# B-'.split()
hold, cut = '...', '==='


def n(p, v):
    return names[p%12] + str(p//12-1) + ':' + str(v)


# Roots and inversions are independent of the contour of the solo.
changes = {
    'gate': 'd d b b g g a a',
    'flight': 'd b f c g d b a',
    'answer': 'b c d d b g e a',
    'river': 'f c d b g c f a',
    'tower': 'g d e a b g a a',
    'home': 'b c d f g a d d',
}
chords = dict(d=(38,3,7), b=(34,4,7), f=(41,4,7), c=(36,4,7),
              g=(43,3,7), a=(33,4,7), e=(40,3,6))
# Phrases in D minor with a raised leading note for the dominant.
verse = [
    [74,69,72,77,76,74], [70,74,77,81,79,77],
    [76,77,72,69,72,76], [79,76,74,72,67,69],
    [70,74,79,81,82,79], [77,76,74,69,65,69],
    [70,72,74,77,76,74], [73,69,76,74,73,69]]
refrain = [
    [77,74,70,72,74,77], [79,76,72,74,76,79],
    [81,79,77,76,74,69], [72,74,77,81,84,81],
    [82,81,77,74,70,74], [79,77,74,70,67,70],
    [76,79,82,79,76,74], [73,76,81,79,76,73]]
bridge = [
    [69,72,77,76,72,69], [67,72,76,74,72,67],
    [65,69,74,77,76,74], [70,69,65,62,65,69],
    [67,70,74,77,74,70], [72,67,64,67,72,76],
    [77,72,69,65,69,72], [73,76,79,81,85,81]]
form = 'gate flight flight answer river river tower flight answer tower answer flight home'.split()
lines = ['title Ash Meridian','ticks 256','bpm 160','lpb 4',
         'inst fm0 bass','inst fm1 brass','inst fm2 strings','inst fm3 pluck_guitar',
         'inst fm4 square_lead','inst fm5 deep_bass','pan fm2 L','pan fm3 R',
         'cols fm0 fm1 fm2 fm3 fm4 fm5 psg0 noise']
order = []
for s,section in enumerate(form):
    name = section+str(s)
    lines.append('pattern '+name)
    order.append(name)
    shift = 2 if s>=10 else 0
    for bar,symbol in enumerate(changes[section].split()):
        root,third,fifth = chords[symbol]
        root += shift
        mid = root+24 if root<40 else root+12
        triad = [mid,mid+third,mid+fifth,mid+12]
        phrase = (verse if section=='flight' else bridge if section=='river' else refrain)[bar]
        times = [(0,3,6,8,10,14),(0,2,4,7,11,12),(0,4,6,9,12,15)][(s+bar)%3]
        quiet = s==4 or s==0 and bar<4
        if section=='tower':
            phrase = [triad[j]+12 for j in (0,2,1,3,2,1)]
        if section=='home':
            phrase = [[77,74,70],[76,72,67],[74,69,65],[69,72,77],
                      [79,77,74],[73,76,81],[86,81,77],[74]][bar]
            times = (0,6,12)
        if s in (1,4,9) and bar%2==0:
            times = (0,6,10,14)
        melody = {t:p+shift for t,p in zip(times,phrase)}
        if section=='tower':
            melody = dict(zip(times,phrase))
        if s in (7,11) and bar in (1,3,5,7):
            # A rising sequence on the return, inverted over the final pedal.
            runs = {1:[70,74,77,81,82,81,77,74],3:[67,72,76,79,84,79,76,72],
                    5:[69,74,77,81,86,84,81,77],7:[69,73,76,79,81,79,76,73]}
            run = runs[bar] if s==7 else runs[bar][::-1]
            melody = {i*2:p+shift for i,p in enumerate(run)}
        last = s==12 and bar>=6
        for t in range(16):
            bass,lead,pad,arp,reply,drum,bell,noise = [hold]*8
            if t==0:
                pad = n(triad[1],53)
            if s==0:
                if t in (0,6,10,12):
                    bass,lead,arp = n(root,100),n(mid,85),n(triad[2],80)
                if t in (5,9,11,15):
                    bass,lead,arp = cut,cut,cut
                if bar>=4 and t in (0,8):
                    reply = n(triad[2]+12,62)+'/424'
            else:
                hits = (0,8) if quiet else (0,3,6,8,11,14) if bar%2 else (0,2,5,8,10,13,15)
                if t in hits:
                    bass = n(root+(12 if t in (3,10,11) else fifth if t in (6,13) else 0),98)
                elif t in (4,7,12):
                    bass = cut
                if t in melody:
                    p = melody[t]
                    lead = n(p-(12 if s in (4,6,9) else 0),88 if not quiet else 67)
                    if t==0:
                        lead += '/434'
                if t==15 and bar%2 and t not in melody:
                    lead = cut
                if t%2==0:
                    j = [0,2,1,2,3,2,1,2][(t//2+bar)%8]
                    arp = n(triad[j],56 if not quiet else 52)
                if s in (2,3,8,10,11):
                    if t in melody:
                        p = melody[t]
                        harmony = max(x for x in triad+[mid-5,mid-12] if x<=p-3)
                        reply = n(harmony,49)
                elif t-3 in melody:
                    reply = n(melody[t-3],43)
                if s in (5,7,10,11) and t in (2,6,10,14):
                    bell = n(triad[(t//4+bar)%3]+12,12)
                elif t%4==3:
                    bell = cut
            if not quiet:
                if t in (0,8, 6 if bar%2 else 11) or (s in (6,9,11) and t==14):
                    drum = 'A-2:125/2FF/A0E'
                elif t in (4,12):
                    drum = 'F-3:104/2DB/A0F'
                    noise = 'w1:9'
                elif t%2==0:
                    noise = 'w0:13'
                if t%2:
                    noise = cut
                if bar in (3,7) and t>=12:
                    drum = n([55,50,47,43][t-12],105)+'/2B0'
                    noise = 'w1:10' if t in (12,14) else cut
                if t in (3,7,10) and drum==hold:
                    drum = cut
            if s in (3,8) and bar%2==0:
                # A two-beat answer in the second voice.
                if t>=8:
                    lead = cut if t==8 else hold
                    reply = n(melody[t]-12,79) if t in melody else hold
            if s==9 and bar>=6:
                if t%4==2:
                    lead,arp,reply = cut,cut,cut
                if bar==7 and t>=10:
                    bass,lead,pad,arp,reply,drum,bell,noise = [cut]*8
            if s==12 and bar==6 and t==8:
                lead = n(78,86)+'/434'
            if last:
                if t==0:
                    bass,arp,reply,drum,noise = n(root,105),n(triad[2],75),n(mid+12,67),'F-2:118/2FF', 'w1:9'
                else:
                    bass,arp,reply,bell = [hold]*4
                    drum = cut if t==2 else hold
                    noise = cut
                if bar==7 and t==11:
                    bass,lead,pad,arp,reply,drum,bell,noise = [cut]*8
            lines.append(' '.join((bass,lead,pad,arp,reply,drum,bell,noise)))
lines += ['order '+' '.join(order),'end']
Path(__file__).with_name('AshMeridian.trk').write_text('\n'.join(lines)+'\n')
