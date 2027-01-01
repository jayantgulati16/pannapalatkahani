"""the opening starts a little further into the move, so that the message can be read at once"""
import os; os.environ['FILM']='31'
import tween2 as Q
O='/home/claude/h3d/f3o/01a'; os.makedirs(O,exist_ok=True); N=94
for k in range(N): x=16+k*(93.0-16)/(N-1); i=min(92,int(x+1e-6)); Q.cv2.imwrite(f'{O}/{k:04d}.png',Q.frame('01a',i,round(x-i,3)),[16,1])
