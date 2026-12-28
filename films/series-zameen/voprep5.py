"""trim pauses, split and place the voices -> v/*.wav, vo4.json (lip-sync, shot time), and lines for subtitles + mix (film time)"""
import wave,json,os,subprocess,numpy as np
D='/home/claude/b3d/voice5/'; O='/home/claude/b3d/v5/'; os.makedirs(O,exist_ok=True); SR=24000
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
L=[('r0','n0','n0',0,None,1.12,.15,'','','पीछे माँ… नीचे पापा…|और मैंने चुन लिया'),
('01','n1','n1',0,None,1.05,.15,'','','मैंने मुन्नी को|पीठ पर उठाया…|और कूद गया!'),('01','m1','m1',0,None,1,3.3,'fake','नकली माँ','रुक जा, बिट्टू!'),
('02','n2','n2',0,None,1.03,.55,'','','पैर ज़मीन से लगे…|और ज़मीन ने…|कुछ नहीं किया'),
('03','p3','p3',0,None,.96,1.3,'papa','पापा','मैं मरा नहीं था, बेटा…|हर रात तुम दोनों को|लेने आता था'),
('04','n4','n4',0,None,1.03,.2,'','','वो मुझे पकड़ने नीचे झुकी…|और जैसे ही उसका हाथ|ज़मीन से लगा…'),
('05','n5','n5',0,None,1,.6,'','','ज़मीन हमें नहीं…|उन्हें खाती थी'),
('06','n6','n6',0,None,1,.7,'','','और मेरी असली माँ…|नीचे आ गई'),
('07','u7','u7',0,None,1.03,.9,'munni','मुन्नी','पापा… मुझे|नीचे मत उतारना'),
('08','n8','n8',0,None,1.05,.4,'','','हम शहर आ गए|पक्का मकान…|न रस्सी… न डर'),
('09','n9','n9',0,None,1,.15,'','','फिर एक रात…|मेरे गाल पर कुछ टपका'),
('10','u10','u10',0,None,1,1.8,'munni','मुन्नी','भैया…|नींद नहीं आ रही?'),
('11','n11','n11',0,None,1,.4,'','','और गाँव की|उस कोठरी में…'),('11','u11','u11',0,None,1.05,3.0,'munni','असली मुन्नी','भैया… मैं यहाँ हूँ…|भैया…'),
('12','n12','n12',0,None,1.1,.6,'','','मुन्नी ने एक बार भी…|ज़मीन नहीं छुई थी')]
VO={}; out=[]
for sh,i,src,a,b,te,t0,sp,lab,tx in L:
    d=cut(src,i,a,b,te); out.append(dict(shot=sh,id=i,t=t0,d=round(d,2),lab=lab,tx=tx)); print(sh,i,'start',t0,'end',round(t0+d,2))
    if sp: VO.setdefault(sh,[]).append([O+i+'.wav',t0,sp])
print('cta',cut('cta','cta')); json.dump(VO,open('/home/claude/b3d/vo5.json','w')); json.dump(out,open('/home/claude/b3d/lines5.json','w'),ensure_ascii=False)
