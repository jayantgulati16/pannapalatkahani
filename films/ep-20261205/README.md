# Ep 18 · Erase-X (भाग 1) — first 2.5D painted episode (post 5 Dec 2026)
Art + voice takes live on branch `art-ep18` (git clone -b art-ep18 --depth 1 … ; copy art/ → /home/claude/ep18/art, voice/ → /home/claude/ep18/voice).
Models: /home/claude/models/da_vits.onnx + u2net.onnx (GitHub release URLs in films/look-2_5d/README.md).
Run in /home/claude/ep18: `python3 prep.py` (depth maps + mattes; p_* painting pieces: see LOG 3 Dec) → `python3 voiceprep.py` →
`python3 ep18.py stills <t|key>… [--nosubs --prefix c_]` / `python3 ep18.py video` (frames → work/frames).
lib25.py = shared helpers (BG depth-parallax, Sprite cards with relight + contact shadow, Faces rig with ECC-aligned
cells, blink/mouth patches, subtitles). Timeline is built from the voice durations (T dict in ep18.py).
