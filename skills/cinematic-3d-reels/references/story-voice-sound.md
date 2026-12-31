# Story, voices, sound

## Script

Write it as a table: shot, seconds, picture, sound, camera, purpose. Structure for 60-130 s:
- **0-2 s:** a voice or a sound and a picture that is already wrong. No logo, no empty landscape. The title may come at 1-3 s.
- **To 30 %:** who he is and what he wants, told by what he does.
- **Every 6-8 s:** one new thing (clue, turn, reveal).
- **About 60 %:** the first twist: something we already saw means something else.
- **End:** second twist or a question. For a series, cut **before** the answer.

Fear comes from order: normal, a small wrong detail, he explains it away, the detail comes back, no explanation left. A monster alone is not a story; what makes people comment is a rule they can work out ("it takes the voice of whoever saw it").

**Logic list** (viewers find every hole):
- Each strange thing has a rule. Write the rules down and check each shot against them.
- Nobody and nothing is in two places at once, unless that is the twist.
- What does each person know at this moment? Nobody reacts to what he has not seen.
- Why does he not simply leave, phone, or switch on the light? Answer it on screen in one line or picture.
- Time, weather, wet clothes, things in the hands match from shot to shot.
- Each clue is paid off, in this part or on a list for a later one.

People who reject a story often say only "maza nahi aaya". Change the idea (stakes, twist, fear), not the wording. Offer something bolder rather than the same thing polished.

## Voices (Gemini TTS)

`python3 gemini_tts.py voice/v1.wav <Voice> gemini-3.8-flash-tts "[persona; style] line"`, check with `python3 gemini_stt.py`. Model names and free limits change: check the current documentation, and generate each line only when the script is final because the daily free quota is small.

- Put direction in **one inline tag** at the start. Long headings are sometimes read aloud.
- Write numbers and English words the way they are spoken ("पार्ट टू"). Use `…` for a pause.
- Direct like a film actor: distance, breath, what he hides. `[a 30-year-old man, out of breath, whispering into a phone, trying not to be heard; slow, voice trembles only at the last word] ...`
- One voice a character for the whole series; keep a list. Good starting points: Achird young man, Charon old and deep, Enceladus breathy whisper, Leda young woman, Algenib rough, Rasalgethi radio, Sulafat warm narrator.
- Speech-to-text every line. It finds swallowed first words and added words; cut those in `voice_prep.py` (`CUT`).
- Never imitate a real person's voice.

The mouth follows the voice: `mouth=.06+.5*talk('v1',u)`.

## Sound (mix.py)

Half of the fear is here. Four layers:
1. **Place:** rain, wind, room, engine. It changes at every cut to a new place; inside is the same rain, low-passed.
2. **Body:** footsteps on the run cycle, cloth, breath, heartbeat, a cup.
3. **Music:** a low drone, sparse notes, a cluster that rises into a cut. Nothing that sounds like a song.
4. **Hits:** boom on the reveal, metal, glass. Few: three or four a film.

Rules:
- Voices are clear on a phone: duck music and place 40-45 % under speech; keep voices around 85 Hz-9 kHz.
- **Drop to near silence 0.4-0.8 s before the scare.** A hit after silence needs no extra loudness.
- Phone speakers lose everything under 150 Hz: give drones and booms harmonics at 200-800 Hz.
- Place things: footsteps left behind him, a whisper at one ear.
- Match a sound to its picture to the frame: read the time from `edit.py` (`A['shot']+t`).

Recordings: use CC0 or licences that allow commercial use. Note file, author, link and licence in a text file. Pixabay sounds may be used inside a video but not passed on as files. Freesound: filter by CC0. Useful set: rain, rain inside a car, thunder, fire, door creak, slow clock, wipers, crash, heartbeat, knock on glass. Put them in `sounds/`.

For real sampled instruments there is the free project lemomo-ai/lemo-opuscar on GitHub (code MIT); read its licence notes for the instrument packs, some need a credit line.
