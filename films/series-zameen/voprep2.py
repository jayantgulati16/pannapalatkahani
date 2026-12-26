"""trim pauses, split and place the voices -> v/*.wav, vo2.json (lip-sync, shot time), and lines for subtitles + mix (film time)"""
import wave,json,os,subprocess,numpy as np
D='/home/claude/b3d/voice2/'; O='/home/claude/b3d/v2/'; os.makedirs(O,exist_ok=True); SR=24000
def rd(p): w=wave.open(p); assert w.getframerate()==SR; return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def wr(p,a): w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
def tight(a,mx=.38):
    k=SR//50; e=np.array([np.sqrt((a[i*k:i*k+k]**2).mean()) for i in range(len(a)//k)]); q=e<max(.004,.06*np.percentile(e,95)); keep=[]; run=0; n=int(mx*50)
    lead=True
    for i,x in enumerate(q):
        run=run+1 if x else 0
        if not x: lead=False
        if (lead and x) : continue
        if run<=n: keep.append(a[i*k:i*k+k])
    b=np.concatenate(keep); f=int(.012*SR); b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); return b
def cut(n,out,a=0,b=None,tempo=1,mx=.38):
    x=tight(rd(D+n+'.wav')[int(a*SR):None if b is None else int(b*SR)],mx); wr(O+out+'.wav',x)
    if tempo!=1: os.rename(O+out+'.wav',O+'_.wav'); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',O+'_.wav','-af',f'rubberband=tempo={tempo}','-ar',str(SR),'-c:a','pcm_s16le',O+out+'.wav'],check=True)
    return len(rd(O+out+'.wav'))/SR
# shot, id, source, a, b, tempo, start in shot, speaker, subtitle label, subtitle
L=[('r0','n0','n0',0,None,1,.1,'','','पिछली रात… मेरे मरे हुए|पापा लौट आए थे'),
('01','m1','m1',0,None,1,.4,'maa','माँ','नीचे… क्या देख रहा था,|बेटा?'),
('02','b2','b2',0,None,1,.15,'bittu','बिट्टू','ग… गुलेल गिर गई थी, माँ।'),('02','m2','m2',0,None,.92,2.75,'maa','माँ','अच्छा बच्चा।'),('02','n2','n2',0,None,1,4.3,'','','उसका हाथ…|बर्फ़ जैसा ठंडा था'),
('03','n3a','n3',0,4.5,1,.1,'','','माँ गई, तो खाट पर|पापा की पर्ची पड़ी थी'),('03','n3b','n3',4.5,None,1,4.0,'','','रात को…|माँ को देखना'),
('04','b4','b4',0,None,1,.35,'bittu','बिट्टू','माँ, तुम कभी|खाती क्यों नहीं?'),('04','m4','m4',0,None,1,3.3,'maa','माँ','मैं… बाद में खाती हूँ।'),
('05','u5','u5',0,None,1,.45,'munni','मुन्नी','भैया… ये सवाल|दोबारा मत पूछना।'),
('06','n6','n6',0,None,1,.2,'','','उस रात मैंने सोने का नाटक किया|एक आँख खुली रखकर'),
('07','n7','n7',0,3.3,1,.3,'','','माँ की खाट ख़ाली थी…|और अब भी हिल रही थी'),
('08','n8a','n8',0,2.8,1,.2,'','','तभी मेरे गाल पर|कुछ टपका'),('09','n8b','n8',2.8,7.2,1,.2,'','','चिपचिपे धागे…|और सब ऊपर जा रहे थे'),
('09','n10a','n10',0,1.2,1,4.55,'','','मैंने ऊपर देखा…'),
('11','m11','m11',0,None,.78,.9,'maa','','“सोया नहीं… बेटा?”'),
('12','n12','n12',0,None,1,.2,'','','सुबह, माँ बिल्कुल|पहले जैसी थी'),('12','m12','m12',0,None,1,2.9,'maa','माँ','रात को बुरा सपना देखा?'),('12','n10b','n10',1.2,None,.9,5.4,'','','पर उसकी परछाई…')]
VO={}; out=[]
for sh,i,src,a,b,te,t0,sp,lab,tx in L:
    d=cut(src,i,a,b,te); out.append(dict(shot=sh,id=i,t=t0,d=round(d,2),lab=lab,tx=tx)); print(sh,i,'start',t0,'end',round(t0+d,2))
    if sp: VO.setdefault(sh,[]).append([O+i+'.wav',t0,sp])
print('cta',cut('cta','cta')); json.dump(VO,open('/home/claude/b3d/vo2.json','w')); json.dump(out,open('/home/claude/b3d/lines2.json','w'),ensure_ascii=False)
