"""Make a level-matched A/B loop. Only --native sends the excerpt to a model."""
import argparse
from array import array
from io import BytesIO
from pathlib import Path
import math
import sys
import wave

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'python'))
from agentic import ear


def segment(path, start, duration):
    with wave.open(str(path)) as wav:
        if wav.getparams()[:3] != (2, 2, 44100):
            raise ValueError('Expected 44.1 kHz stereo PCM16')
        wav.setpos(round(start*44100))
        n = round(duration*44100)
        samples = array('h', wav.readframes(n))
    if len(samples) != 2*n:
        raise ValueError('Excerpt exceeds duration')
    if sys.byteorder != 'little':
        samples.byteswap()
    rms = math.sqrt(sum(x*x for x in samples)/len(samples))
    if not rms:
        raise ValueError('Silent excerpt')
    return samples, rms


def pair(paths, start, duration):
    if start < 0 or not 1 <= duration <= 20:
        raise ValueError('Use a nonnegative start and 1–20 seconds')
    parts = [segment(p, start, duration) for p in paths]
    target = min(min(r, 29000*r/max(map(abs, s))) for s,r in parts)
    out = BytesIO()
    with wave.open(out, 'wb') as writer:
        writer.setparams((2,2,44100,0,'NONE','not compressed'))
        for samples,rms in parts:
            gain = target/rms
            for i,x in enumerate(samples):
                fade = min(i//2, (len(samples)-1-i)//2, 220)/220
                samples[i] = round(x*gain*fade)
            if sys.byteorder != 'little':
                samples.byteswap()
            writer.writeframes(samples.tobytes())
            writer.writeframes(bytes(44100))
    return out.getvalue()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('a')
    p.add_argument('b')
    p.add_argument('--start', type=float, default=40)
    p.add_argument('--seconds', type=float, default=6)
    p.add_argument('--out', default='output/AB.wav')
    p.add_argument('--native', action='store_true')
    args = p.parse_args()
    dest = Path(args.out)
    if dest.resolve() in (Path(args.a).resolve(), Path(args.b).resolve()):
        p.error('Output must differ from the inputs')
    data = pair([args.a,args.b], args.start,args.seconds)
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_bytes(data)
    print(dest, 'A then B, 250 ms gap')
    if args.native:
        adapter = ear.adapter_from_env()
        if not adapter:
            p.error('CHIPGEN_AUDIO_ENDPOINT missing. Local A/B saved, no audio sent.')
        check = ear.verify(adapter)
        if not check['verified'] or not check.get('music',{}).get('passed'):
            p.error('Audio probes failed. No music sent.')
        print(adapter.name, adapter.listen(data,
              'Two equal-duration clips A then B. Compare lead clarity, rhythmic accents, '
              'and separation. Give a timestamped musical observation for each and '
              'one concrete score edit. If unclear, say so.'))


if __name__ == '__main__':
    main()
