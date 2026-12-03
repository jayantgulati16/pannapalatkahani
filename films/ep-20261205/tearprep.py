"""make a 'dry' version of the crying face (painted tear streaks removed) so we can animate real tears on it"""
import sys; sys.argv = ['x', 'none']; __file__ = '/home/claude/ep18/ep18.py'
exec(open('/home/claude/ep18/ep18.py').read().split("if __name__")[0])
import cv2, numpy as np
img = (FA.cells[6][0] * 255).astype(np.uint8)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
box = np.zeros(img.shape[:2], np.uint8); box[366:575, 225:470] = 1
inside = cv2.erode((FA.cells[6][1] > 0.9).astype(np.uint8), np.ones((9, 9), np.uint8))
med = cv2.medianBlur(img, 25); hm = cv2.cvtColor(med, cv2.COLOR_BGR2HSV)
V, S = hsv[..., 2].astype(int), hsv[..., 1].astype(int); Vm, Sm = hm[..., 2].astype(int), hm[..., 1].astype(int)
mask = (((V - Vm > 14) | (Sm - S > 35)) & (box > 0) & (inside > 0)).astype(np.uint8)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
mask = cv2.dilate(mask, np.ones((7, 7), np.uint8))
dry = cv2.inpaint(img, mask * 255, 6, cv2.INPAINT_TELEA)
cv2.imwrite('/home/claude/ep18/work/face6_dry.png', dry)
cv2.imwrite('/home/claude/ep18/work/face6_chk.jpg', np.hstack([img, cv2.cvtColor(mask * 255, cv2.COLOR_GRAY2BGR), dry])[280:620, :])
