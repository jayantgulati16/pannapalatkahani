import sys; sys.path.insert(0, '/home/claude/ep18')
from lib25 import *
import cv2, numpy as np
bg = BG('/home/claude/ep18/art/dining.png', '/home/claude/ep18/work/dining_disp.npy')
f = bg.render(dict(x=768, y=1300, z=1.08), blur=6) * 0.55
L = cv2.imread('/home/claude/ep18/flat/sheet/00000.png', cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
rgba = np.dstack([L[..., :3], L[..., 3:4]])
# soft contact shadows under the full-body figures
for x, y in [(180, 800), (540, 800), (900, 800), (180, 1390), (540, 1390), (900, 1390)]:
    sh = np.zeros((FH, FW), np.float32); cv2.ellipse(sh, (x, y + 4), (70, 12), 0, 0, 360, 0.45, -1); f *= (1 - cv2.GaussianBlur(sh, (0, 0), 8))[..., None]
f = comp(f, rgba, np.float32([[1, 0, 0], [0, 1, 0]]))
f = place(f, text_rgba(['Erase-X · नए पात्र (flat cartoon)'], 60, fill=(255, 255, 255), stroke=7), FW / 2, 70, 1)
f = place(f, text_rgba(['पीछे: पेंटेड 3D बैकग्राउंड · आगे: हिलने-चलने वाले कार्टून'], 34, fill=(255, 214, 90), stroke=5), FW / 2, 135, 1)
for x, y, t in [(180, 840, 'आरव'), (540, 840, 'आरव — चलते हुए'), (900, 840, 'आरव — फ़ोन'), (180, 1430, 'पापा'), (540, 1430, 'पापा — गुस्सा'), (900, 1430, 'पापा — शांत सुबह'),
                (135, 1890, 'रोना'), (405, 1890, 'झटका'), (675, 1890, '"आप कौन?"'), (945, 1890, 'प्यार')]:
    f = place(f, text_rgba([t], 36, fill=(255, 255, 255), stroke=5), x, y, 1)
cv2.imwrite('/home/claude/outputs/Erase-X flat character sheet.jpg', (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
