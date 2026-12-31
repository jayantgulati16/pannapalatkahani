"""contact sheet, one row a shot, up to 8 frames: v/bin/python sheet.py <folder f|t> <shot> ... -> sheet.png. Look at it before and after every render."""
import cv2,numpy as np,glob,sys
R=[]
for n in sys.argv[2:]:
    g=sorted(glob.glob(f'{sys.argv[1]}/{n}/[0-9]*.png'))
    if not g: print('no frames:',n); continue
    k=sorted({int(i) for i in np.linspace(0,len(g)-1,8)}); im=[cv2.resize(cv2.imread(g[i]),(243,432)) for i in k]; print(n,len(g),'frames; shown:',*[g[i][-8:-4] for i in k]); R.append(im)
if R: m=max(map(len,R)); cv2.imwrite('sheet.png',np.vstack([np.hstack(r+[np.zeros((432,243,3),np.uint8)]*(m-len(r))) for r in R])); print('sheet.png')
