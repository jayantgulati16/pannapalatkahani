---
name: cinematic-3d-reels
description: Makes complete vertical story films (Reels, Shorts) in a cinematic 3D cartoon look, entirely with code - script, comic for approval, characters, sets, light, moving film camera, Hindi voices, sound design, render, edit, posting. Comes with a working Blender (bpy) engine, human characters, forest, house, car, rain and fog, camera helpers and render scripts. Use it whenever someone asks for an animated story, a horror/suspense/sci-fi/love short film, a reel or short with 3D characters, an episode of a series, "kahani ka video banao", "camera angle cinematic karo", "movie jaisa lage", a comic or storyboard before a video, or asks how to render such a video without a graphics card, even when they do not mention Blender or 3D.
---

# Cinematic 3D reels

You make a short film the way a small film crew does: story first, then a storyboard the person approves, then voices, then shots with a camera that moves for a reason, then sound, then the edit. Everything is code, so it runs on an ordinary 2-core machine with no graphics card and no image or video generator.

What comes out: 1080x1920, 24 fps, 60-140 s, clean lines and flat paint over real light, -14 LUFS.

## Read these when you get there

| File | When |
|---|---|
| `references/camera.md` | before designing any shot: how to choose the move, 14 recipes with code |
| `references/engine.md` | before writing `film.py`: sets, people, faces, hands, light, render settings, speed, known traps |
| `references/story-voice-sound.md` | before writing the script, the voices and the mix |
| `references/comic-edit-post.md` | for the approval comic, titles, final checks, thumbnail and posting |

## Set up (once, about 1-5 minutes)

```
sh <skill>/scripts/setup.sh ~/studio3d
cd ~/studio3d
sh run.sh film.py chase,behind,zoom 432 4 0.5,2,3.5 t        # nine small test frames, about 10 s each
v/bin/python sheet.py t chase behind zoom                     # -> sheet.png, look at it
```

This installs Blender as a Python module, downloads free (CC0) people, skins, clothes and textures from npm, and copies the engine. `film.py` holds three demo shots; look at them before writing your own, because they show the pattern that everything else follows. Running `setup.sh` again refreshes the engine and leaves your film files alone.

Only pip, npm, python 3.11+, ffmpeg are needed. The comic and titles also need Playwright with Chromium. Voices need a Gemini API key that belongs to the person you work for: ask for it, keep it in the environment variable `GEMINI_API_KEY` or `/root/.gemini_key` (chmod 600), and never write it into a repository, a message or a log.

## The flow

The person decides at four points. A full render takes hours, so an unapproved story costs a day.

1. **Topic.** Offer 3 one-line stories with the hook, the twist and the genre. Mark the one you would take. Wait: do not choose for them.
2. **Script.** Shot by shot: what we see, what we hear, how the camera moves. Check it with the logic list in `story-voice-sound.md`. Send, wait for the OK.
3. **Comic.** Render one small frame a key moment (8-16 frames), lay them out with `comic.py`, send the pages. This is the cheap place to change faces, costumes, angles and order. Wait for the OK.
4. **Voices.** Generate, listen by speech-to-text, trim with `voice_prep.py`. Voices come before the timeline because a line decides how long its shot is.
5. **Edit list.** Fill `edit.py` (shots, seconds, voice cues); `python3 edit.py` warns about overlaps.
6. **Shots.** Write `build(n)` in `film.py`. Test every shot small at 3-4 moments (`432 4 0.3,1.5,3 t`), look at the sheet, fix, test again. Do this for all shots before any full render.
7. **Full render.** `setsid nohup sh render_all.sh >/dev/null 2>&1 &`. It is resumable. Look at finished shots while others run.
8. **Smoothness check.** Draw 24 real frames a second (`FPS=24` in `edit.py`). Viewers wrote "it lags" under a film drawn at 12. Only for a shot where just the camera moves may you use `FPS=12` and `tween.py`, which rebuilds the frame between from depth. Count distinct frames of the finished file with `mpdecimate`: it must be close to 24 a second.
9. **Sound.** Write the cues in `mix.py`, run it.
10. **Titles and assembly.** `python3 titles.py`, `python3 assemble.py` -> `out/film.mp4`.
11. **Check** (list below), then send the film. **Post only after the person says yes** to this film, on this platform, at this time.

Tell the person how long it will take: frames = seconds x 24, about 30 s a frame on 2 cores, so one minute of film is about 12 hours. Measure on your own machine with one final-quality frame first and use that number.

If background jobs stop when your turn ends, keep the turn alive with waits under 10 minutes, one at a time. `render_all.sh` continues where it stopped.

## What makes it look like a film

These are the lessons that changed a person's reaction from "maja nahi aaya" to "perfect":

- **The camera always moves, and each move says something.** Closer = more afraid. Pulling back = he is alone, or something else is here. Up = he is small. A move without a reason looks like a screensaver. One main move a shot, eased in and out, plus a tiny hand-held tremble.
- **Two or three layers of depth in every frame:** something dark and near, the person, something behind. Focus travels between them.
- **Show the face.** The viewer feels fear through a reaction. For every scary thing there is a shot of somebody seeing it.
- **Light tells the story.** Cold blue from outside, one small warm source (lamp, window, headlamp) on the face. Leave parts of the frame black. Motivated by something in the scene.
- **People are never frozen:** breath, blinking, eyes that lead the head, small head drift, mouth that follows the voice.
- **Hide the monster.** Out of focus, half in the frame, in a reflection, in the shadow on a wall. Then one clear look, short.
- **Silence before the hit.** Cut the sound for half a second, then the scare.
- **Something new every 3-6 s:** a question, a clue, a reveal, a sound.

## Defaults that worked (ask the person for theirs)

- No subtitles and no narration text on the picture; only a small part badge, the title early on, and the end card.
- For a series: write "Part 2", never how many parts there will be, and no day or time for the next one.
- The last picture is a question the viewer needs answered; the end card repeats it.
- Always render geometry at the full 1080x1920. Never enlarge a small video: it looks torn on a phone.
- All characters, places and music are original. No film or game characters, no real people, no brands.

## Before you send the film

- `ffprobe`: 1080x1920, 24 fps, expected length, audio present; loudness about -14 LUFS, true peak under -1 dB.
- Pull 2-3 frames from **every** shot of the finished file and look at them at full size: eyes cropped, hands through objects, floating feet, black frames, double edges, badge over a face.
- Run speech-to-text on the finished audio and compare with the script: lines hidden under effects show up here.
- Watch the order once with the script next to it: does each clue get its answer, is anyone in two places?
- Say honestly what you could not check.
