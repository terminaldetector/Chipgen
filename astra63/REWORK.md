# Low Orbit · Night Shift

[Скачать комплект / Download bundle](https://github.com/terminaldetector/Chipgen/archive/refs/heads/releases/astra63-reworks.zip)

В распакованном архиве откройте `astra63/loop.html`. Выберите A/B и нажмите «Цикл». Сначала звучит исходная версия, затем новая. Длительность каждого фрагмента 6 секунд, паузы по 250 мс. Громкость выровнена по RMS. Полные WAV, MP3 320 кбит/с, IT и VGM находятся в `output/`.

Open `astra63/loop.html` in the extracted bundle. Select A/B and click Loop. The original plays first, followed by the revision. Clips are six seconds each with RMS matching and 250 ms gaps. Full WAV, 320 kbps MP3, IT and VGM files are under `output/`.

| Score | Listen for / Что сравнить |
|---|---|
| [Low Orbit](LowOrbit.sch) | 0:50 · longer lead phrases, portamento and two panned echoes / скольжение, длинные фразы и эхо в двух каналах |
| [Night Shift](NightShift.trk) | 0:16 · lower brass lead and drum accents / медная солирующая партия ниже на октаву и акценты ударных |
| Night Shift | 1:42 · stripped-down FM break / разреженная партия FM |

## Reference study / Ориентиры

The five local IT modules were indexed with the Schism corpus tool. Four additional modules were studied outside the checkout. [Deus Ex](https://modarchive.org/index.php?request=view_by_moduleid&query=155905) credits Alexander Brandon in the sample names. [Unreal Tournament](https://modarchive.org/index.php?request=view_by_moduleid&query=68851), [Foregone Destruction](https://modarchive.org/index.php?request=view_by_moduleid&query=68847) and [Unreal #9](https://modarchive.org/index.php?request=view_by_moduleid&query=48242) show different approaches to rhythm and instrument control across several composers. The Genesis references were Contra Overdrive from [Contra Hard Corps](https://www.zophar.net/music/sega-mega-drive-genesis/contra-hard-corps) and Jesper Kyd’s Night Mission from [Red Zone](https://www.zophar.net/music/sega-mega-drive-genesis/red-zone).

В исходном Bathysphere не использовалась колонка эффектов. В Low Orbit добавлены изменения громкости D, портаменто G и повторы Q. В Night Shift партия PSG уступает место коротким репликам FM. Обе аранжировки основаны на собственных партитурах Chipgen. Чужие модули, партии и записи в новые треки не включены.

## Rebuild / Сборка

From the repository root with the dependencies listed in the README. Run the first command only if the base WAVs are missing. These scripts regenerate the scores and replace their renders. Save manual edits first.

Из корня проекта. Первая строка нужна только при отсутствии исходных WAV. Скрипты перезаписывают генерируемые партитуры и аудио.

```sh
sh astra63/render.sh
sh astra63/rework.sh
python3 astra63/compare.py output/Bathysphere.wav output/LowOrbit.wav --start 50 --out output/check.wav
```

The last command is local. Adding `--native` sends generated probes to the configured `CHIPGEN_AUDIO_ENDPOINT` using `CHIPGEN_AUDIO_MODEL` and `CHIPGEN_AUDIO_KEY`. Only after both probe sets pass does it send the A/B excerpt. Use only an endpoint you trust. Keep keys outside the repository.

Без флага `--native` сравнение выполняется локально. С этим флагом плагин отправляет тестовые сигналы на настроенный сервер. Только после успешной проверки тонов и музыки передаётся фрагмент A/B. Используйте доверенный сервер и храните ключ вне репозитория.
