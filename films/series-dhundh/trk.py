"""Jayant's track (nastelbom, Pixabay 636017). hits() = exact attack times; piece(a,d,SR) = stereo, less rumble and more body so phones can play it"""
import subprocess,numpy as np,soundfile as sf
P='/home/claude/studio/films/sounds/horror-suspense-tune__nastelbom__pixabay-636017.mp3'
P2='/home/claude/studio/films/sounds/whispers-behind-the-tribal-mask__emand-edroff__pixabay-586308.mp3'
def piece(a,d,SR,P=P): subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',P,'-af','highpass=f=38,lowshelf=g=-6:f=110,equalizer=f=320:t=q:w=.8:g=5,highshelf=g=7:f=1400','-ac','2','-ar',str(SR),'/tmp/_trk.wav'],check=True); return sf.read('/tmp/_trk.wav',dtype='float32',always_2d=True)[0]
def hit(near,w=.8):
    x=piece(near-w,2*w,16000).mean(1); k=80; e=np.array([np.sqrt((x[i:i+k*4]**2).mean()) for i in range(0,len(x)-k*4,k)]); r=e[8:]-e[:-8]; return near-w+(int(r.argmax())+4)*k/16000
if __name__=='__main__': print({n:round(hit(n),3) for n in(2.0,16.1,24.5,30.9,53.0,90.0,83.0)})
