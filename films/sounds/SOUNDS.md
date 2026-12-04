# Sound library (real recordings) — only CC0 or licences that allow commercial use without attribution
Use in mix.py: `x, sr = sf.read(os.path.join(HERE, '../sounds/<file>'))` (mp3 reads via soundfile ≥1.1; else ffmpeg → wav first), resample to SR, place with add().
Keep every file's source + licence here. Never add CC BY-NC / ND / "personal use" files (the channel is monetised).

| file | what | length | source | licence | sent by |
|---|---|---|---|---|---|
| rain-and-thunders__humanoide9000__324588.mp3 | steady heavy rain with rolling thunder; loud thunder near 3.0, 9.3, 12.8, 15.8, 23.0, 31.3, 34.0, 38.3, 40.8, 48.3, 51.8, 58.5, 61.8, 65.8, 73.8 s | 87.4 s, 48 kHz stereo, 128 kbps | https://freesound.org/s/324588/ (humanoide9000) | CC0 1.0 (checked: shows under Freesound's CC0 filter) | Jayant, 2 Dec 2026 |
| heartbeat-80bpm__loudernoises__332819.flac | clean heartbeat, lub-dub pairs at 80 bpm (one beat every 0.75 s, ~45 beats, starts at 0.0 s); speed up with atempo/resample for panic | 30.0 s, 44.1 kHz mono (stored as lossless FLAC) | https://freesound.org/s/332819/ (loudernoises) | CC0 1.0 (checked: shows under Freesound's CC0 filter) | Jayant, 2 Dec 2026 |
| train-horn__jayant.mp3 | real Indian train horn, two-tone (~623 / 714 Hz), starts at ~1.0 s, ~4.5 s long with a decay | 6.8 s, 44.1 kHz stereo | sent by Jayant (source not stated) | LICENCE TO CONFIRM with Jayant before the monetised final (CC0 / no-attribution only) | Jayant, 4 Dec 2026 |
| train-running__jayant.mp3 | real running train (wheels on rails, steady rhythm), loops well; resample slower/faster for braking/departing | 5.6 s, 48 kHz stereo | sent by Jayant (source not stated) | LICENCE TO CONFIRM with Jayant before the monetised final | Jayant, 4 Dec 2026 |
| dog-bark__dragon-studio__pixabay-450454.mp3 | real dog barking, 11 barks (onsets 0.02, 0.30, 0.54, 1.10, 2.20, 2.44, 2.74, 3.38, 3.68, 4.38, 4.76 s); bark() slices them one by one | 5.4 s, 48 kHz | Pixabay sound 450454 by Dragon Studio (from the file name) | Pixabay Content License (free commercial use, no attribution) — to double-check the listing | Jayant, 4 Dec 2026 |
