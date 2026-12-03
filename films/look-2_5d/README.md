# 2.5D painted look (test, 3 Dec 2026)
Jayant: "character bhi painting seh ache dekhte hai, 3d mein ache nhi dekh rahe" → test of painted 2D art + 3D-feeling camera.
Art: Jayant makes it HIMSELF in the Gemini app (his Pro plan; the API image model would bill) with 3 prompts: character sheet
(front + 3/4, plain grey bg), face sheet (6 faces: neutral, eyes closed, aa, oo, ee, scared), room background (9:16, no people).
He sends the images; they are NOT stored in this public repo.
Pipeline (CPU, ~35 s render for 6.6 s):
- prep.py: Depth-Anything-V2-small ONNX (github.com/fabio-sim/Depth-Anything-ONNX release v2.0.0, depth_anything_v2_vits.onnx)
  → disparity map of the room; ISNet ONNX (github.com/danielgatis/rembg release v0.0.0, isnet-general-use.onnx) → character mattes
  (holes filled by flood-fill). Both download from GitHub releases (huggingface.co is blocked).
- render.py: backward depth-parallax warp of the room (camera push-in + lateral move, near pixels move/scale more), character
  as a flat card at the floor disparity of its feet, relit (cool night + warm lamp left + blue rim right) + contact shadow;
  close-up = face sheet bust over a blurred room (lens blur), faces aligned with ECC (init from matte), blink/mouth by feathered
  region patches, scared = full-face crossfade, flip-kick shake. Notification card text via PIL + raqm (FreeSans has Devanagari).
- Keep the visible Gemini sparkle out of frame (frame the camera away from that corner); label AI art when posting.
Open: lip-sync from Gemini voice (aa/oo/ee patches ready), more body poses (needs more sheet poses from Jayant).
