#!/bin/sh
set -eu
python3 slipstream/compose.py
python3 python/chipgen.py slipstream/Slipstream.trk -o slipstream/Slipstream.wav --vgm slipstream/Slipstream.vgm
ffmpeg -v error -y -i slipstream/Slipstream.wav -metadata title=Slipstream -c:a libmp3lame -b:a 320k slipstream/Slipstream.mp3
