#!/bin/sh
# Run from the checkout root. Existing generated audio is replaced.
set -eu
mkdir -p output
if [ "${1:-}" != --master-only ]; then
    python3 astra63/compose.py
    python3 astra63/orchard.py
    python3 python/chipgen.py astra63/RainRelay.trk -o output/RainRelay.raw.wav --vgm output/RainRelay.vgm
    python3 python/chipgen.py astra63/FerricRun.trk --bank examples/neon_transit_bank.json -o output/FerricRun.wav --vgm output/FerricRun.vgm
    python3 python/chipgen.py astra63/SunlitOrchard.trk -o output/SunlitOrchard.wav --vgm output/SunlitOrchard.vgm
    (cd schism-chipgen && python3 -m schism build ../astra63/Bathysphere.sch -o ../output/Bathysphere.it --wav ../output/Bathysphere.wav --strict)
fi
cd output
ffmpeg -nostdin -loglevel error -y -i RainRelay.raw.wav -af 'highpass=f=24,afade=t=in:d=0.015,volume=-1.5dB' -c:a pcm_s16le RainRelay.wav
for song in RainRelay FerricRun Bathysphere SunlitOrchard; do
    ffmpeg -nostdin -loglevel error -y -i "$song.wav" -metadata album=CHIPGEN_RELEASE_ASTRA63 -metadata title="$song" -c:a libmp3lame -b:a 320k "$song.mp3"
done
