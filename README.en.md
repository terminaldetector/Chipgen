# Chipgen · CHIPGEN_RELEASE_ASTRA63

[Русский](README.md) · [Download the music and source bundle](https://github.com/terminaldetector/Chipgen/releases/tag/CHIPGEN_RELEASE_ASTRA63) · [Score notation](START_HERE.md) · [Schism manual](schism-chipgen/README.md)

> **GPT-6.3 Astra and native hearing**
> The goal is a model that writes a score, renders it with Chipgen, listens to the result, adjusts notes, timbre and balance on its own, then listens again. That cycle requires an audio input the model can actually hear. These revisions used score review, engine diagnostics and signal measurements. Neither native listening nor the availability of GPT-6.3 Astra was verified here.

Chipgen drives the NES APU and Mega Drive FM and PSG emulators from text scores. Its Schism sibling builds editable Impulse Tracker modules with instruments generated from recipes. The two command lines remain independent.

| Track | System | Length | Source | Export |
|---|---|---:|---|---|
| Rain Relay | NES | 2:34 | [TRK](astra63/RainRelay.trk) | VGM |
| Ferric Run | Mega Drive | 2:34 | [TRK](astra63/FerricRun.trk) | VGM |
| Bathysphere | Schism Tracker | 2:32 | [SCH](astra63/Bathysphere.sch) | IT |
| Sunlit Orchard | Mega Drive | 2:30 | [TRK](astra63/SunlitOrchard.trk) | VGM |

Unzip the complete bundle. Open `astra63/loop.html`, select a track and set the loop boundaries in seconds. The WAV and 320 kbps MP3 files are in `output/`. NSF export is unavailable. Open Bathysphere.it directly in Schism Tracker to edit the patterns and instruments.

## Build and test

Use Python 3.10+, a C compiler, FFmpeg with libmp3lame, libopenmpt and Schism Tracker for the second playback check. Run from the checkout root.

```sh
python3 python/build_cores.py
python3 tests/run_tests.py
(cd schism-chipgen && python3 tests/run_tests.py)
sh astra63/render.sh
```

The last command regenerates scores from Python and replaces generated audio. Save any hand edits separately or [render a single score](astra63/README.md).
