"""P3 shots 02/03: it is day outside, so the window glows warm instead of night teal. originals kept in f3n/"""
import glob,os,shutil,sys; import numpy as np; from PIL import Image,ImageFilter
for n,x0 in(('02',.80),('03',.90)):
    os.makedirs(f'f3n/{n}',exist_ok=True)
    for p in sorted(glob.glob(f'f3/{n}/0*.png')):
        o=p.replace('f3/','f3n/'); os.path.exists(o) or shutil.copy(p,o)
        im=Image.open(o).convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape; r,g,b=a[...,0],a[...,1],a[...,2]
        m=((b>r*1.9)&(b>g*1.05)&(b>50)); Y,X=np.mgrid[0:H,0:W]; m&=(X>x0*W)&(Y>.12*H)&(Y<.50*H)
        M=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)); k=np.asarray(M.filter(ImageFilter.GaussianBlur(1.2))).astype(float)[...,None]/255; gl=np.asarray(M.filter(ImageFilter.GaussianBlur(38))).astype(float)[...,None]/255
        lum=(a.max(2,keepdims=True)/max(1,np.percentile(b[m],70) if m.any() else 1)).clip(.6,1.15); day=np.array([252,226,170.])*lum
        out=a*(1-k)+day*k; out=255-(255-out)*(1-gl*.42*np.array([1,.82,.5])); Image.fromarray(out.clip(0,255).astype('uint8')).save(p)
