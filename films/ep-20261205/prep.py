import cv2, numpy as np, onnxruntime as ort
A='/home/claude/ep18/art/'; W='/home/claude/ep18/work/'
s=ort.InferenceSession('/home/claude/models/da_vits.onnx')
def depth(img):
    H0,W0=img.shape[:2]
    x=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2RGB),(518,518),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    d=s.run(None,{'l_x_':x.transpose(2,0,1)[None].astype(np.float32)})[0][0]
    d=cv2.resize(d,(W0,H0),interpolation=cv2.INTER_CUBIC); return ((d-d.min())/(d.max()-d.min())).astype(np.float32)
for bg in ['aarav_room','papa_room_night','papa_room_day','dining','trunk']:
    d=depth(cv2.imread(A+bg+'.png')); np.save(W+bg+'_disp.npy',d); cv2.imwrite(W+bg+'_disp.png',(d*255).astype(np.uint8))
seg=ort.InferenceSession('/home/claude/models/u2net.onnx')
def matte(img):
    h,w=img.shape[:2]
    x=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2RGB),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-0.5
    o=seg.run(None,{seg.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]
    o=(o-o.min())/(o.max()-o.min()); return cv2.resize(o,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
# matte each sprite region separately (one figure per crop works best)
crops={'papa_tear':('papa_sheet',1700,2560),'papa_front':('papa_sheet',150,800),
       'aarav_sit':('aarav_poses',150,920),'aarav_phone':('aarav_poses',1040,1560),'aarav_run':('aarav_poses',1600,2540),
       'aarav_front':('aarav_sheet',330,1080),'papa_sit':('papa_poses',120,1050),'hug':('hug',600,1600)}
for k,(src,x0,x1) in crops.items():
    im=cv2.imread(A+src+'.png')[:,x0:x1]; m=matte(im)
    cv2.imwrite(W+k+'.png',im); cv2.imwrite(W+k+'_m.png',(m*255).astype(np.uint8))
for f in ['aarav_faces','papa_faces']:
    im=cv2.imread(A+f+'.png'); cv2.imwrite(W+f+'_m.png',(matte(im)*255).astype(np.uint8))
print('ok')
