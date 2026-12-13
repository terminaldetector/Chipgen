#!/bin/sh
# Run from the Chipgen repository root.
set -eu
python3 meridian/compose.py
python3 python/chipgen.py meridian/AshMeridian.trk -o meridian/AshMeridian.wav --vgm meridian/AshMeridian.vgm
ffmpeg -nostdin -v error -y -i meridian/AshMeridian.wav -af afade=t=out:st=155.55:d=0.45 meridian/AshMeridian.tail.wav
mv meridian/AshMeridian.tail.wav meridian/AshMeridian.wav
ffmpeg -nostdin -v error -y -i meridian/AshMeridian.wav -metadata title='Ash Meridian' -c:a libmp3lame -b:a 320k meridian/AshMeridian.mp3
