# LOOK: Blender 3D (test 24 Dec 2026, waiting for Jayant's verdict)
Jayant sent screenshots of a 3D horror reel ("ese character tum bana sakte ho"). This is our OWN design: never copy that channel's characters.
- Setup: python3.13 venv, `pip install bpy numpy pillow` (bpy 5.3.1 is on PyPI). Cycles CPU + denoise; EEVEE is far slower here (no GPU).
- kohra.py: Hero (village chowkidar: mustard monkey cap, round glasses, khaki coat, checked muffler, lantern, lathi; pose() = gaze, lids, brows, mouth, IK arms/legs, finger curl), Churel (red ghunghat, ember eyes, root arms, bangles, backward feet), world() (banyan forest, fog, moon), aim(), grade().
- stills.py <shots> <width> <spp>; clip.py <spp> [frames] = 6.5 s acting test, 12 poses/s; snd.py = synthesised sound.
- Speed on 2 cores: 540x960 at 14 spp about 22 s/frame; 720x1280 at 40 spp about 2 min. 60 s of film at 12 poses/s = 720 frames = about 4.5 h.
- Paths are hard-coded to /home/claude/b3d.
