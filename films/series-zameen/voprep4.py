"""trim pauses, split and place the voices -> v/*.wav, vo4.json (lip-sync, shot time), and lines for subtitles + mix (film time)"""
import wave,json,os,subprocess,numpy as np
D='/home/claude/b3d/voice4/'; O='/home/claude/b3d/v4/'; os.makedirs(O,exist_ok=True); SR=24000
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
L=[('r0','n0','n0',0,None,1.2,.1,'','','माँ मिल गई थी…|पर ठीक पीछे,|एक और माँ खड़ी थी'),
('01','m1','m1',0,None,1.05,.5,'fake','नकली माँ','अब तू सब जान गया, बेटा…|तो अब तू भी…|यहीं लटकेगा'),
('02','a2','a2',0,None,1.05,.55,'maa','असली माँ','भाग बिट्टू! भाग!|और कोई रस्सी मत छूना!'),
('03','n3','n3',0,None,1.05,.2,'','','मैंने मुन्नी का हाथ पकड़ा…|और भागा'),
('04','n4','n4',0,None,1,.55,'','','तभी मेरा पैर फिसला…|और मैंने रस्सी पकड़ ली'),
('05','n5','n5',0,None,1.28,.3,'','','एक रस्सी हिली…|और पूरे गाँव ने एक साथ|मेरी तरफ़ देखा'),
('06','k6','k6',0,None,1.05,.7,'kaka','रस्सी काका','मैंने कहा था ना, बेटा…|रस्सी सबको|पकड़ के रखती है'),
('07','n7','n7',0,None,1.03,.2,'','','वो पुल पर नहीं…|पुल के नीचे से|आ रहे थे'),
('08','n8','n8',0,None,1,.1,'','','सामने…|गोपी खड़ा था'),('08','g8','g8',0,None,1,2.6,'gopi','गोपी','देख बिट्टू…|कुछ नहीं होता!'),
('09','n9','n9',0,None,1.03,.1,'','','आगे पुल ख़त्म…|और नीचे… पापा!'),('09','p9','p9',0,None,1,3.5,'papa','पापा','कूद जा, बेटा!|नीचे कूद जा!'),
('10','m10','m10',0,None,1,.5,'fake','नकली माँ','मत कूद, बेटा…|ज़मीन खा जाएगी!'),
('11','u11','u11',0,None,1.03,.35,'munni','मुन्नी','भैया… पापा तो|मर गए थे ना?|फिर नीचे… कौन है?'),
('12','n12','n12',0,None,1,.3,'','','पीछे माँ… नीचे पापा…|तुम होते…|तो कूदते?')]
VO={}; out=[]
for sh,i,src,a,b,te,t0,sp,lab,tx in L:
    d=cut(src,i,a,b,te); out.append(dict(shot=sh,id=i,t=t0,d=round(d,2),lab=lab,tx=tx)); print(sh,i,'start',t0,'end',round(t0+d,2))
    if sp: VO.setdefault(sh,[]).append([O+i+'.wav',t0,sp])
print('cta',cut('cta','cta')); json.dump(VO,open('/home/claude/b3d/vo4_.json','w')); json.dump(out,open('/home/claude/b3d/lines4.json','w'),ensure_ascii=False)
