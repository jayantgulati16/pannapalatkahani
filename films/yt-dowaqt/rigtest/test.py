import sys, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "part1"))
import real as R, board as B, rig_real as G
poses = [("35", "tired", {}, None), ("25", "bright", dict(wl=(150,-976), wr=(-150,-976), cups=True), None),
         ("35", "panic", dict(wl=(188,-1600), wr=(-188,-1600)), dict(y=0)),
         ("35", "panic", dict(wl=(188,-2000), wr=(-188,-2000)), dict(y=400)),
         ("25", "panic", G.run_pose(0.25), None), ("25", "panic", G.run_pose(0.75), None),
         ("35", "panic", dict(wl=(120,-1250), wr=(-120,-1250), fist=True), None)]
s = '<rect width="1920" height="1080" fill="#2a3040"/>'
for i, (k, ex, p, h) in enumerate(poses):
    s += f'<g transform="translate({140 + i*270},{1000}) scale(0.5)" filter="url(#paint)">{G.raghav(k, ex, p, h)}</g>'
(HERE / "t.html").write_text(B.page(s).replace("../../yt-platform0/fonts/", "../../yt-platform0/fonts/"))
