# Engine

Contents: 1 How a shot is written · 2 How a frame is made · 3 Sets · 4 People · 5 Acting · 6 Light and mood · 7 Commands and speed · 8 Known traps

## 1 How a shot is written

`film.py` has one function. `build(n)` makes the stage for shot `n` once; the inner `f(u)` places everything at shot time `u` (seconds) and returns the look.

```python
if n=='07':
    s=V9_(amb=(.07,.12,.24), amb_e=1.0)          # empty scene + ambient colour and strength. ALWAYS assign to s
    room(); M=Man()                               # set, actor
    area((2,-1,2.4),(0,0,1.5),(1,.7,.4),40,.4)    # place, looks at, colour, watts, size
    lights0(); cam(40,2.8)                        # after ALL lights: lights0 remembers their power, dim() uses it
    def f(u):
        M.set(u, head=(0,0,20*ss(1,2,u)), blink=blk(u,.8), mouth=.06+.5*talk('v1',u)); M.at((0,0,0),180); upd()
        h=head_(M.h); aim(...)
        return dict(IN, fog=(.04,.06,.09), glows=[])   # RAIN outdoors, IN indoors; add only what differs
return f
```
Everything must depend on `u` only (no `random()` without a seed, no state carried from the last frame), because frames are rendered out of order after a restart.

Look keys: `fog` colour, `dens` fog thickness, `start` metres before fog begins, `low` ground mist, `rain` 0-1.5, `glows` list of `(x,y,radius,colour,strength)` with `*P_(point)`, `grade` multiplies the picture (`(0,)*3` = black), `vig` dark corners, `soft` blur the frame, `seed`.

## 2 How a frame is made

1. Cycles renders colour small (864 px wide, 4 samples, denoised): real light, shadow, reflection.
2. The same scene is rendered at 1080x1920 with free shaders that only write normals, object id and distance.
3. The colour is lifted to full size along those exact edges. This is why it is sharp although it is fast.
4. Ink lines, stepped tones, fog by distance, rain, glows, lens blur, grade are painted in 2D (`hq.ink`).
5. Depth and camera are saved per frame. With `FPS=12`, `tween.py` uses them to rebuild the frame in between; the camera is then smooth, people are not. For people in motion render at `FPS=24`.

## 3 Sets

| Call | What |
|---|---|
| `woods(road=lambda y:(centre_x,half_width), n=60, near=[(x,y,radius)], clear=1.3, seed=, y=(3,44), keep=lambda x,y:...)` | forest with a mud track along +y; returns `z(x,y)`, the ground height. Put feet at `z(x,y)` |
| `bungalow(place, yaw, lit=(1,))` | two-floor timber house, porch, chosen windows lit |
| `yard()` | clearing before the house with chair, cup, fire: returns `z,chair,table,man` |
| `room()` | small upstairs room: bed, window, wall clock; `hall(...)`: hall with fireplace and stairs |
| `door2(p,yaw,open)`, `chair`, `cup`, `kettle`, `clock2`, `lantern`, `dslr`, `frame`, `photo`, `key` | props |
| `car(p,yaw,lights_on)`, `truck`, `bus`, `cabin()` | vehicles outside, and the inside of the car with wet glass (`cabin` returns car and windscreen; `flip(e)` gives a function from car to world) |
| `stone44(p,z,num)` | old milestone |

Build anything else from `box(centre,size,material,parent,bevel)`, `lathe([(z,r)...],m)`, `tube(points,r,m)`, `prism`, `meshob(name,verts,faces,m)`, `text`. Materials: `mat(name,rgb,rough,metal=,coat=,emit=)`, `paint` (old, chipped), `fabric(name,rgb,rgb2,pattern)`, scanned ones: `ph('brown_planks_04',1,sc=,tint=,wet=)`, `acg('WoodFloor041',...)`, `scan('knotted_pine_bark',...)`. See `lib/env` and `lib/scans` for all names. An image as a sign: `sign('horn',width,...)` from `signs/*.png`; draw new Hindi signs with the browser and save them there.

A set needs only what the camera sees. Three walls and a dark box behind the door are enough.

## 4 People

Ready: `rohan()`, `harikaka()` (old man in a shawl), `meera(ghost=True)`, `suraj()`, `dev(guard=False)`, `saaya2()` (burnt shadow creature, red eyes). Wrap a standing actor in `Man()`; `Man(make=nisha)` for your own.

New person, see `nisha` in `film.py`:
- `base(name, gender 0-1, age .1875 child / .5 young / 1 old, muscle, weight, height, race=(caucasian,asian,african), tint=skin colour, skin=file, extra={shape: amount})`.
- Skins: `skin_<young|middleage|old>_<caucasian|asian|african>_<male|female>.jpg`. Use `tint` for the right tone: about (.62,.45,.35) to (.70,.52,.42) for North Indian faces.
- Hair: `short(H,top=.07,side=.026,mess=.7)`, `longhair(H,L=.4,part=.008)`, `brows`, `beard`. Then `shade(h,H,[(h.sc,.9)])` so the scalp is not pale.
- Ready clothes (`h.wear('outfits',id,bright=)`): `male_casualsuit01`-`06`, `male_elegantsuit01`, `male_worksuit01`, `female_elegantsuit01`, `female_sportsuit01`, `toigo_female_suit`, `toigo_dress_with_tiered_skirt`, `toigo_halter_dress_midi`, `mindfront_kimono`. Shoes `shoes01`-`06`, hats `fedora01`. Avoid `female_casualsuit01` in close shots: a logo is printed on the shirt. All ids: `lib/ara/catalog.json`.
- Indian clothes are sewn and simulated: `C.kurta(...)`, `C.pants(...)`, `strip` (dupatta), `cape` (shawl), then `dress(...)`. Copy from `harikaka` or `meera` in `cast.py`.
- End with `h.done(); bend(h,pose)`.

Give each character one shape you recognise in silhouette (hair, shoulders, shawl, hat) and one colour nobody else has.

## 5 Acting

- `M.set(u, head=(nod,roll,turn), neck=, blink=, mouth=, gaze=(turn,up), breath=, face={...}, **bones)`, `M.at(place,yaw)`; yaw 180 looks along +y.
- `face` keys: `eyebrows_LR_up/inner_up/down`, `eye_left_opened_up`, `eye_right_closure`, `mouth_open`, `mouth_corner_puller` (smile), `mouth_depression`, `mouth_retraction`, `mouth_compression`, `nose_left_dilatation` ... `LR` = both sides. 0.3 is subtle, 1 strong, over 1.8 breaks. `Man` starts from a frightened face (`AF`): set its keys to 0 for a calm one.
- Hands: `'reach.R':(target, elbow_direction, fingers_direction, palm_direction, (finger_bend,thumb_bend))`, in the actor's own space (he looks to -y, so in front is negative y). Look at every hand in a big test frame.
- Running or walking: `**gait(phase, strength)`, phase = `u*2*pi*steps_per_second/2`; speed must match (1.75 m/s and 1.45 cycles a second for the demo run) or he slides.
- Order in a reaction: eyes first (0.1 s), then the head (0.3 s), then the shoulders. Then hold still.
- Wind: `flutter(h)` once, `wind(u)` each frame. Flicker: `dim(1+.14*jit(u,9,5),[lamp])`.

## 6 Light and mood

Start with three lights: big cold one from above and behind (hundreds to thousands of watts outdoors, 30-200 in a room), a small warm one near the face (7-30), a rim from behind. Then remove what you do not need.

| Mood | Recipe |
|---|---|
| Night rain | ambient (.07,.12,.24), cold area light from behind, one warm window with a glow |
| Dread indoors | ambient .4-.55, face lit from below or one side, black doorway behind |
| Sci-fi | cyan or magenta edge light, dark ambient, thin fog, screens as `mat(...,emit=2)`, glow in the eye |
| Love, memory | warm low light, soft background with small glows, f 2.0, slow orbit (demo shot `meet`) |

Judge light on the test sheet at phone size. If you do not see at once where to look, there is too much of it.

## 7 Commands and speed

`sh run.sh film.py <shot[,shot]> <width> <samples> [seconds,seconds|all] [folder]`
- Quick test: `432 4 0.3,2,3.8 t` about 10-20 s a frame. Face or hand check: `648 6`.
- Final: `864 4 all` (writes 1080x1920 to `f/`), about 30-40 s a frame on 2 cores, 2-4 GB memory. One render at a time.
- `sh render_all.sh` for all shots, `sh render_all.sh "07 08"` for some, `sh progress.sh` to see where it is. To redo a shot, delete `f/<shot>` and `f24/<shot>`.
- `v/bin/python tween.py 07` only when the film is drawn at 12.
- Faster: shorter shots, fewer hairs (`n=`), fewer trees out of view. Do not lower the 1080 pass.

## 8 Known traps

- **`s` must be the global scene.** `s=V9_(...)` inside `build` needs `global s` (it is there). `stage.py` is exec'd, not imported, for this reason.
- Nothing moves although you moved it: call `upd()` before reading a position.
- Double edges or speckles in the in-betweens: something rides with the camera. Set `SUB[0]=((x,y,z),1)` for a followed person, `((x,y,z),0)` for a car you sit in. Put shots with burnt-in screen text into `HUDS` in `edit.py`.
- A face with a pale scalp line: `shade` missing. Hair over the whole face: `part` too large.
- Grey hands through cups: finger bend too small or target 2 cm off; test big.
- Flicker between frames: a seed that depends on time. Keep seeds fixed.
- Very dark result: `lights0()` was called before the last light, or `grade` is still 0.
- A creature lit evenly looks like a toy. One edge, eyes, teeth, nothing more.
- The renderer was killed: out of memory. `render_all.sh` starts the shot again and continues.
