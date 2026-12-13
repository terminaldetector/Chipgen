#!/bin/sh
set -eu
python3 cinder/compose.py
python3 python/chipgen.py cinder/CinderSpire.trk -o cinder/CinderSpire.wav --vgm cinder/CinderSpire.vgm
ffmpeg -nostdin -y -v error -i cinder/CinderSpire.wav -metadata title='Cinder Spire' -c:a libmp3lame -b:a 320k cinder/CinderSpire.mp3
