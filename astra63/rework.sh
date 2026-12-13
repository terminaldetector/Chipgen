#!/bin/sh
set -eu
mkdir -p output
if [ ! -f output/Bathysphere.wav ] || [ ! -f output/FerricRun.wav ]; then
    echo "Render the original scores first with sh astra63/render.sh" >&2
    exit 1
fi
python3 astra63/rework.py
(cd schism-chipgen && python3 -m schism build ../astra63/LowOrbit.sch -o ../output/LowOrbit.it --wav ../output/LowOrbit.wav --strict)
python3 python/chipgen.py astra63/NightShift.trk --bank examples/neon_transit_bank.json -o output/NightShift.wav --vgm output/NightShift.vgm
for song in NightShift LowOrbit; do
    ffmpeg -nostdin -loglevel error -y -i "output/$song.wav" -c:a libmp3lame -b:a 320k "output/$song.mp3"
done
python3 astra63/compare.py output/Bathysphere.wav output/LowOrbit.wav --start 50 --out output/OrbitAB.wav
python3 astra63/compare.py output/FerricRun.wav output/NightShift.wav --start 16 --out output/ShiftAB.wav
