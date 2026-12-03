import cv2, numpy as np, onnxruntime as ort
W='/home/claude/look25/'
# --- depth of the room
room=cv2.imread(W+'room.png')
H0,W0=room.shape[:2]
s=ort.InferenceSession('/home/claude/models/da_vits.onnx')
x=cv2.resize(cv2.cvtColor(room,cv2.COLOR_BGR2RGB),(518,518),interpolation=cv2.INTER_AREA).astype(np.float32)/255
x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
d=s.run(None,{'l_x_':x.transpose(2,0,1)[None].astype(np.float32)})[0][0]
d=cv2.resize(d,(W0,H0),interpolation=cv2.INTER_CUBIC)
d=(d-d.min())/(d.max()-d.min())
np.save(W+'work/disp.npy',d.astype(np.float32))
cv2.imwrite(W+'work/disp.png',(d*255).astype(np.uint8))
# --- matte cutouts with ISNet
seg=ort.InferenceSession('/home/claude/models/u2net.onnx')
def matte(img):
    h,w=img.shape[:2]
    x=cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2RGB),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    x=(x-0.5)/1.0
    o=seg.run(None,{seg.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]
    o=(o-o.min())/(o.max()-o.min())
    return cv2.resize(o,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
body=cv2.imread(W+'body.png'); faces=cv2.imread(W+'faces.png')
# front figure = left half of body sheet
bl=body[:, :1376]
m=matte(bl); cv2.imwrite(W+'work/body_m.png',(m*255).astype(np.uint8))
mf=matte(faces); cv2.imwrite(W+'work/faces_m.png',(mf*255).astype(np.uint8))
print('ok',d.shape)
