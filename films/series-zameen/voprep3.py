"""trim pauses, split and place the voices -> v/*.wav, vo3.json (lip-sync, shot time), and lines for subtitles + mix (film time)"""
import wave,json,os,subprocess,numpy as np
D='/home/claude/b3d/voice3/'; O='/home/claude/b3d/v3/'; os.makedirs(O,exist_ok=True); SR=24000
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
L=[('r0','n0','n0',0,None,1,.15,'','','मेरी माँ…|इंसान नहीं थी'),
('01','n1','n1',0,None,1,.5,'','','घर में एक कोठरी थी,|जहाँ जाना मना था|आज… अंदर से कोई खटखटा रहा था'),
('02','n2','n2',0,None,1,.15,'','','चाबी माँ के गले में थी…|और माँ दिन में सोती थी|खुली आँखों से'),
('03','n3','n3',0,None,1,.15,'','','मैंने हाथ बढ़ाया…|और उसकी पुतलियाँ|मेरी तरफ़ घूम गईं'),
('04','n4','n4',0,None,1.1,.3,'','','कोठरी में दो गठरियाँ|लटक रही थीं|एक बड़ी… और एक छोटी'),
('05','n5a','n5',0,2.8,1,.15,'','','तभी…|बड़ी वाली हिली!'),
('06','n5b','n5',2.8,None,1,.1,'','','अंदर… माँ थी'),('06','a6','a6',0,None,1,2.0,'maa','असली माँ','बिट्टू… मेरा बच्चा!'),
('07','a7','a7',0,None,1.03,.3,'maa','असली माँ','बेटा… बाहर जो है,|वो मैं नहीं हूँ!'),
('08','a8','a8',0,None,1,.3,'','असली माँ','तीन साल पहले वो रस्सी से उतरी…|और मेरा चेहरा पहन लिया'),
('09','b9','b9',0,1.2,1,.1,'','बिट्टू','और… गाँव वाले?'),('09','a9','a9',0,None,1,1.6,'','असली माँ','इस गाँव में…|अब कोई इंसान नहीं है'),
('10','a10','a10',0,3.0,1,.35,'maa','असली माँ','बिट्टू… उस छोटी गठरी में तो…'),
('11','u11','u11',0,None,1,.5,'munni','मुन्नी','भैया… देखो,|माँ जाग गई है'),
('12','m12','m12',0,None,.86,1.2,'fake','नकली माँ','मिल गई…|तुझे तेरी माँ?')]
VO={}; out=[]
for sh,i,src,a,b,te,t0,sp,lab,tx in L:
    d=cut(src,i,a,b,te); out.append(dict(shot=sh,id=i,t=t0,d=round(d,2),lab=lab,tx=tx)); print(sh,i,'start',t0,'end',round(t0+d,2))
    if sp: VO.setdefault(sh,[]).append([O+i+'.wav',t0,sp])
print('cta',cut('cta','cta')); json.dump(VO,open('/home/claude/b3d/vo3.json','w')); json.dump(out,open('/home/claude/b3d/lines3.json','w'),ensure_ascii=False)
