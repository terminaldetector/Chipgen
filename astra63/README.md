# Astra 63 · Партитуры / Scores

Выполняйте команды из корня проекта. Чтобы изменить музыку вручную, отредактируйте TRK или SCH и запустите соответствующую строку ниже. Для новой версии WAV NES и всех MP3 затем запустите последнюю команду. Для неё нужны все четыре рендера.

Run from the project root. Edit the TRK or SCH directly and run the corresponding command. The last command needs all four renders and rebuilds the NES master and all MP3s.

```sh
mkdir -p output
python3 python/chipgen.py astra63/RainRelay.trk -o output/RainRelay.raw.wav --vgm output/RainRelay.vgm
python3 python/chipgen.py astra63/FerricRun.trk --bank examples/neon_transit_bank.json -o output/FerricRun.wav --vgm output/FerricRun.vgm
python3 python/chipgen.py astra63/SunlitOrchard.trk -o output/SunlitOrchard.wav --vgm output/SunlitOrchard.vgm
(cd schism-chipgen && python3 -m schism build ../astra63/Bathysphere.sch -o ../output/Bathysphere.it --wav ../output/Bathysphere.wav --strict)
sh astra63/render.sh --master-only
```

## Listening guide / Что слушать

* **Rain Relay** — две пульсовые партии обмениваются фразами над треугольным басом. At 51.2 s the drums drop out for four bars. The NES WAV uses a 24 Hz high-pass filter to remove DMC bias, a 15 ms fade-in and 1.5 dB of headroom. VGM retains the register stream.
* **Ferric Run** — синкопы в гитарной партии и короткие ответы PSG. Compare 12.8–25.6 s with the raised-key return at 128–140.8 s. FM5 stays free for DAC drums. The engine flags frequent DAC activity and close FM voicings.
* **Bathysphere** — номер паттерна меняется каждые четыре такта. Compare the plucked line at 45.7 s with the brighter return at 121.9 s. The instrument recipes come from the Schism sibling’s Glass Engine demo. Chipgen writes the IT, libopenmpt plays it into the WAV.
* **Sunlit Orchard** — отдельная тема в размере 6/8 с колокольными ответами. The original melody moves from G major to A major at 120 s and returns home at 135 s. The arrangement uses Chipgen’s built-in patches. Soleil Plaza was a reference for the interplay between voices. Close FM voicings remain in places.

Open `loop.html` beside the scores after unpacking the whole bundle. The player loops a time range in seconds. Browser seeking is approximate. / Распакуйте весь архив вместе с папкой output. Точность границ повтора зависит от браузера.

## Source history / История

* Chipgenmain at `c87d069` includes the study and hearing work from `2b1ef10` and the early main branch. The original core and test files are unchanged.
* The complete tree from `claude/schism-chipgen` at `f9d959c` lives under `schism-chipgen/`. It has its own Python import root and tests.
* The older sector corpus at `bdd7f33` and the optional expansion at `93fbbfd` stay separate. [Additional corpus instructions](https://github.com/terminaldetector/Chipgen/blob/93fbbfd/corpus/dokachka/README.md). The assembled ZIP omits legacy input archives 37dg.7z and python/archigveNew.zip. GitHub’s automatic source snapshots follow the tag.

## Schism Tracker compatibility / Совместимость

Use [Schism Tracker 20240129](https://github.com/schismtracker/schismtracker/releases/tag/20240129) for the cross-player suite, as documented in [COVERAGE.md](../schism-chipgen/docs/COVERAGE.md). After a key-off, the carry test measures about −7.8 dB on the 20250313 Debian package and upstream 20261102. It expects the envelope to restart within 0.5 dB. Bathysphere does not set the carry flag.

Для тестов с двумя проигрывателями выберите версию 20240129. В более новых версиях после отпускания ноты меняется поведение огибающей с флагом carry. В Bathysphere этот флаг не используется.

## Older Mega Drive logs / Старые записи Mega Drive

For Genesis VGM/VGZ files with a short header, including the Soleil Plaza log, use the command below with your own input file and a new output path. Chipgen's standard header reader can interpret music at offset 0x50 as an OPL clock. This helper pads the header in memory and updates the offsets before handing the unchanged commands to Chipgen.

Если у VGM короткий заголовок, стандартный проигрыватель может принять музыку за частоту OPL. Команда ниже дополняет заголовок в памяти и воспроизводит исходные команды в Chipgen. Укажите собственный файл и свободный путь для WAV.

```sh
python3 astra63/legacy_vgm.py input.vgz reference.wav
```

## Measured listening loop / Измерения при сведении

Optional setup for Linux x86-64 with Python 3.12. The commands below use a separate Essentia wheel environment for the Chipgen hearing plugin. The plugin measures files locally. To compare versions, save a copy before re-rendering and pass both WAV paths to `measure.py`. Use `--timbre` for the spectral analysis. The browser loop can be used separately.

Дополнительный анализ выполняется локально. Сохраните прежний WAV перед рендером и передайте обе версии в `measure.py`. Ключ `--timbre` добавит спектральный анализ. Эти измерения не подтверждают прослушивание моделью.

```sh
python3 -m venv ../hearing
../hearing/bin/pip install --only-binary=:all: essentia==2.1b6.dev1389 numpy==1.26.4 six==1.17.0 pyyaml==6.0.4
export CHIPGEN_HEARING_PYTHON="$PWD/../hearing/bin/python"
export CHIPGEN_HEARING_CACHE="$PWD/output/hearing-cache"
python3 tests/run_tests.py test_hearing
python3 astra63/measure.py output/RainRelay.wav output/FerricRun.wav output/Bathysphere.wav output/SunlitOrchard.wav
```
