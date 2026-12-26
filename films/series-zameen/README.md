# ज़मीन मत छूना — 5-part 3D horror series (story liked by Jayant 25 Dec 2026: "Yeh interested hai")
Setup: `python3 -m venv v && v/bin/pip install bpy numpy pillow` in /home/claude/b3d, copy the .py files there, `mkdir out`.
- kit.py = materials, meshes, lights, camera, grade (from ep-20261226) · people.py = Person('bittu'|'munni'|'maa'|'fake'|'papa'), everything root-local, so rot=(0,pi,0) puts someone on the ceiling · stilts.py = village set, deck, huts, bridges, lanterns · sheet.py <shots> <scale> <samples>: family bittu munni maa papa fake face shadow gaon.
- Speed on 2 cores: 900x1000 at 44 samples about 90 s; half size at 14 samples about 8 s.
## Rules of the look
- Nakli = same face, but its SHADOW has 8 legs (shadow-only tubes, invisible to the camera). At night: black eyes, 4 small eyes on the forehead, long arms, many teeth. The bindi stays a normal bindi.
- Munni's 8-leg shadow shows for a blink after Part 3.
## Story: see LOG.md, 25 Dec. Change asked by Jayant: tell the clue to EVERYBODY
Part 5 ending: drop on the cheek → Munni on the ceiling → cut back to the store room: the SMALL bundle moves, "Bhaiya… main yahan hoon." → replay of Munni's 8-leg shadow.
## Part 1 comic (Ep 24)
rooms.py = interiors, hanging cot, pots, chappal, vines, clothesline, forest floor, dawn() · comic1.py <01..12> <scale> <samples> = the 12 key frames (9:16) · text in films/comic/ep24.json. New cast in people.VAR: gopi, kaka (Rassi Kaka), gmaa (Gopi's mother), v1, v2.
Panel at 756x1344 / 32 samples: 70-150 s. The film needs about 900 poses per 75 s.
make_comic.mjs here: import playwright through createRequire and set CHROME=/opt/pw-browsers/chromium-*/chrome-linux64/chrome.
## Part 1 film
make_voice.sh → voprep.py (cuts, vo.json, lines1.json) → film1.py via run_all.sh (720x1280, 10 samples, 12 poses/s, 20-46 s a frame, about 8 h, resumable) → mix1.py (lemo .venv python) → subs1.py → final1.sh. Check every raised finger and that feet stay on the legs (both went wrong once, fixed in people.py and film1.py: h.f[0] is the index finger).
