"""links f2 (even) + f2h (odd) -> fs30/<shot>/%05d.png, 24 real drawings a second; a missing one is rebuilt with tween2"""
import os,sys
os.environ['FPSO']='24'; from edit30 import E
import tween2 as Q
miss={}
for n,d in E:
    O=f'fs30/{n}'; os.makedirs(O,exist_ok=True)
    for k in range(round(d*24)):
        p=f'{O}/{k:05d}.png'; src=f'/home/claude/h3d/f2/{n}/{k//2:04d}.png' if k%2==0 else f'/home/claude/h3d/f2h/{n}/{k:04d}.png'
        if os.path.lexists(p): os.remove(p)
        if os.path.exists(src): os.symlink(src,p)
        else:
            miss[n]=miss.get(n,0)+1
            if '--fill' in sys.argv: Q.cv2.imwrite(p,Q.frame(n,k//2,.5),[16,1])
print('missing',miss)
