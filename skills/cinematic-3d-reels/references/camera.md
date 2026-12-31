# Camera

Contents: 1 How to choose · 2 The tools · 3 Fourteen recipes · 4 Lens and framing · 5 Cutting · 6 Mistakes seen in real tests

## 1 How to choose a move

Ask three questions for each shot, and write the answers in the script:
1. **What does the viewer learn or feel at the end that they did not at the start?** The move is the way from the first to the second.
2. **Whose eyes?** With him (behind his shoulder), at him (we see what he does not), or somebody else's (low, still, through branches).
3. **What is the last frame?** Design it first, as a still. Then find a start from which the move to it is a discovery.

| Feeling | Move |
|---|---|
| Fear grows | slow push-in, lens slightly longer, 2-4 degrees of roll creeping in |
| He is alone, small | crane up and back, or a high long-lens view |
| Something is behind him | hold on his face, focus slides past him |
| Panic | hand-held right behind him, wide lens, fast footsteps |
| Shock, the ground goes away | dolly zoom |
| We should not be here | camera low, still, half covered by something near |
| A clue | insert: start on the object, close, then find the face |
| A false calm | smooth, slow sideways drift around a table or chair |

Vary them. Two push-ins in a row feel like one. A useful rhythm: wide with movement, close and slow, insert, reaction, wide.

## 2 The tools (in stage.py)

- World: metres, z up, people face **-y** and stand at z = 0; eyes are at about 1.62 (use `head_(h)`). A camera at negative y looks at their face.
- `cam(lens, f)` once in the setup. `f` = aperture for blur (2.0 strong, 2.8 normal, 4 mild). Leave it out for all-sharp wides.
- `aim(place, target, roll, focus=point, lens=mm)` in every frame.
- `ss(a,b,u)`: 0 to 1 between second a and b with soft start and end. `lp` mixes numbers, `lv` mixes points.
- `hh(u, amount, speed)`: hand tremble. `.002` tripod with life, `.004` calm hand, `.008` nervous, `.018` running.
- `jit(u, seed, speed)`: smooth noise -1..1 for flicker, shake, drift.
- `flash(u, t1, t2)`: lightning. `P_(point)`: where a 3D point is on screen (for glows).

Pattern: `a = ss(start, end, u)`; `aim(lv(P0, P1, a) + hh(u, .004), lv(T0, T1, a), roll, focus=..., lens=lp(L0, L1, a))`.
Let the move start a little before the cut and end a little after it (`ss(-.3, 4.3, u)` in a 4 s shot), so the shot is already alive in its first frame.

## 3 Recipes

`h` is a point at the actor's head: `h = head_(M.h)`. Numbers are for an adult in a 9:16 frame.

**1 Crane from object to face.** Begins with a mystery object, ends on who is doing it.
```
a=ss(.9,3.2,u); aim(lv(cup+V((.26,-.62,.10)), cup+V((.42,-1.08,-.05)), a)+hh(u,.004), lv(cup, h, a*.8), .05-.04*a, focus=lv(cup,h,ss(1.5,2.3,u)), lens=lp(46,33,a))
```
**2 Around the empty chair.** From the side to behind an empty seat, looking at the person talking to it. When something moves there, the lens is already in the right place.
```
a=ss(0,5,u); aim(lv((2.35,.02,1.30),(1.50,-2.35,1.04),a)+hh(u,.006), lv((0,0,1.08),(.5,0,.9),a), -.02+.05*a, focus=lv(chair,h,ss(.5,1.4,u)*(1-ss(3.5,3.9,u))), lens=lp(34,31,a))
```
**3 Chase, then lift** (demo shot `chase`). Knee-high behind the runner; the camera climbs while he runs on, and the house grows over him. Lights that follow him move with him. Set `SUB[0]=((x,y,z),1)` so the in-betweens know he travels with the camera.

**4 Hand-held to the door.** Two legs of the walk, then a small stop; shake fades as he stops.
```
w=1-ss(2.2,3,u); p=lv(lv((-.25,-6.2,1.46),(-.10,-3.15,1.46),a),(.04,-1.95,1.50),b); aim(p+hh(u,.016*w+.004,2.1), lv(door,h,ss(2.4,4,u)), .02*math.sin(u*2.4)*w, lens=lp(27,37,b))
```
**5 Rack focus with a secret** (demo shot `behind`). His face is sharp and calm; behind him a shape, too soft to be sure of, comes nearer. Do not rack to it: the viewer sees it and he does not. Raise only the eye glow.

**6 Dolly zoom** (demo shot `zoom`). The face keeps its size while the room stretches: `lens = L0*distance/distance0`.
```
d=lp(1.75,.72,a); aim(h+direction*d, h, -.05-.05*a, focus=h, lens=72*d/1.75)
```
Needs depth behind him: a corridor or a window works better than a wall.

**7 Pull back to reveal the shadow.** Starts as a normal close-up, ends with what the wall shows.
```
a=ss(.6,6.4,u); aim(lv((-.10,-1.05,2.10),(.10,-1.85,1.55),a), lv(h,(.20,.9,2.62),a), -.05+.02*a, focus=lv(h,wall,ss(3.6,5,u)), lens=lp(36,31,a))
```
**8 First-person crash.** Camera in the seat (`C = flip(car)` gives car coordinates), shake grows, at the hit it jumps forward 34 cm, then black for 0.4 s, then sound only.
```
im=ss(hit-.02,hit+.05,u); sh=.012+.10*im*math.exp(-max(0,u-hit)*5); aim(C(-.24+sh*jit(u,1,18),.10-.34*im,1.46+sh*jit(u,2,18)), C(-.12,-3,1.40-.10*im), .02+.16*a, lens=lp(31,21,a))
```
**9 Insert that turns into a portrait.** Close on the hands or a latch (lens 45-60, 40 cm away), then tilt up along the arm to the eyes.

**10 One cup, two cups, then who poured them.** A sideways drift over a table: each half second uncovers one more thing. Reveal by movement, not by cutting.

**11 Whisper.** Two heads in one frame, 80 cm away, lens 60 to 52. Focus on the listener; the mouth at his ear stays soft, sharp for half a second, soft again.

**12 From above.** High camera (`z` 4), long lens slowly longer (33 to 52): rain, a figure, and the thing that only this height shows.

**13 Stepped zoom through a viewfinder.** 1x, 4x, 12x with a tiny overshoot and a blur at each step (`l=30/44/64`, `HUD[0]='ZOOM 4x'`). Between two steps something has changed.

**14 Low crawl over the floor.** From 46 cm up, following wet footprints, focus moving along with them; the second pair of prints appears while we look.
```
a=ss(-.3,4.9,u); aim(lv((-.30,-3.55,.46),(.02,-2.45,1.02),a)+hh(u,.004), lv(first,last,a), .06-.09*a, focus=lv(first,last,a), lens=30)
```

## 4 Lens and framing for 9:16

- 24-31 mm: action, places, near the ground. 36-46 mm: one or two people. 50-72 mm: faces, whispers, inserts.
- Under 28 mm never closer than 1 m to a face: it bends.
- Phone apps cover the top 220 px and the bottom 420 px and the right edge at the bottom: keep faces, hands and clues between y = 250 and y = 1480.
- Eyes on the upper third. Give space in the direction he looks; take it away (space behind him) when something comes from there.
- Roll 0 = calm. 2-3 degrees = something is off. 5 degrees only for seconds of panic. Values in `aim` are radians: .05 is about 3 degrees.

## 5 Cutting

- Shot length: 2-3 s in action, 4-6 s for tension, up to 8 s for one line that must land.
- Cut on movement, on a sound, or on a look (he looks, we see what he sees, we see his face).
- Keep the axis: if he looks left in one shot, the thing he sees looks right in the next.
- Change size clearly between two shots of the same person (wide to close), otherwise it jumps.
- Let the next shot's sound start 0.2-0.4 s early now and then; it pulls the eye over the cut.
- Three black frames before a scare are worth more than a louder scream.

## 6 Mistakes seen in real tests

- Face half out of the frame at the END of a move: always test first, middle and **last** frame.
- Focus left on the old point: pass `focus=` every frame, from the live head position.
- The camera passes through a tree or a door frame: test 4 moments, not 2.
- The eyes looked at nothing: compute the gaze to a point, or cheat the head 5-10 degrees until it reads.
- Everything moved at the same time (camera, person, light): nobody knew where to look. One thing leads.
