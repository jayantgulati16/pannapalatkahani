import cv2,numpy as np,glob,sys
R=[]
for n in sys.argv[1:]: g=sorted(glob.glob(f'p3t/{n}/[0-9]*.png')); R+= [cv2.resize(cv2.imread(x),(270,480)) for x in g]
W=7; R+=[np.zeros((480,270,3),np.uint8)]*((-len(R))%W); cv2.imwrite('/tmp/sh3.png',np.vstack([np.hstack(R[i:i+W]) for i in range(0,len(R),W)]))
