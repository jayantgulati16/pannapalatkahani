import sys; sys.path.insert(0, '/home/claude/ep18')
from lib25 import *
import cv2, numpy as np, glob, subprocess, os
bg = BG('/home/claude/ep18/art/dining.png', '/home/claude/ep18/work/dining_disp.npy')
fs = sorted(glob.glob('/home/claude/ep18/flat/walk/*.png')); os.makedirs('/home/claude/ep18/flat/wf', exist_ok=True)
for i, fp in enumerate(fs):
    t = i / 24; p = ease(t / 4.5)
    cam = dict(x=820 + 60 * p, y=1380, z=1.18 + 0.06 * p, tx=40 - 80 * p, push=0.04)
    f = bg.render(cam)
    L = cv2.imread(fp, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    a = L[..., 3:4]; rgb = L[..., :3]
    xx = np.linspace(0, 1, FW)[None, :, None]
    rgb = np.clip(rgb * np.array([0.86, 0.93, 1.02]) + rgb * (1 - xx) * 0.12 * np.array([0.3, 0.6, 1.0]), 0, 1)   # warm morning light from the window (left)
    ys, xs = np.where(a[..., 0] > 0.5)
    if len(xs):
        sh = np.zeros((FH, FW), np.float32); cv2.ellipse(sh, (int(xs.mean()), int(ys.max()) + 4), (95, 16), 0, 0, 360, 0.5, -1)
        f *= (1 - cv2.GaussianBlur(sh, (0, 0), 10))[..., None]
    f = f * (1 - a) + rgb * a
    f = vignette(f, 0.3)
    cv2.imwrite('/home/claude/ep18/flat/wf/%05d.jpg' % i, (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', '24', '-i', '/home/claude/ep18/flat/wf/%05d.jpg', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '/home/claude/outputs/Erase-X flat walk test.mp4'], check=True)
print('ok', len(fs))
