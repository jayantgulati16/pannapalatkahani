# Erase-X in the 3D-cartoon look (Ep 14–17 pipeline)
Copy of films/ep-20261204 (3D engine) + changed p_cast.js (o.short / o.rolled sleeves, hair "messy") and p_draw.js (faceOn o.rect = rectangular glasses).
Sheet: `MAIN=p_sheet_erase.js sh build.sh` then still.mjs t = 0 1 2 3.3 10 11 12 13.
Copy the rest of the engine files from films/ep-20261204.

## Ep 18 film (3 Dec, Jayant "Banao")
p_erase_main.js = _pose.js + _regs.js + _rigs.js + _helpers.js (from ep-20261204 p_main.js: room, textures, blur, blink) + _tl.js (T + SUBS from the 2.5D build's work/timeline.json + voice.json) + _main.js (3 sets: Aarav's room x≈0, Papa's bedroom x≈20, dining x≈40; 14 shots; poses incl. 'floor', 'tear', 'cry', 'phone'; Papa lying = root rotated −90° under the quilt; blue light sweep + forehead glow in FX).
Build: `MAIN=p_erase_main.js sh build.sh`. Render: r3d.sh (9 still batches of 6.25 s, two queues; re-render the dropped last frame of each batch).
Overlays (rip insert with the Gemini scooter painting, Erase-X app UI, title, badge, subtitles, notification, end card): /home/claude/ep18/post3d.py (imports the 2.5D ep18.py helpers — keep films/ep-20261205/ep18.py + lib25.py + the art branch art-ep18). Audio = the 2.5D mix (same timeline).
