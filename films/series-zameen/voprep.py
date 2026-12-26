"""trim pauses, split and place the voices -> v/*.wav, vo.json (lip-sync, shot time), and lines for subtitles + mix (film time)"""
import wave,json,os,subprocess,numpy as np
D='/home/claude/b3d/voice1/'; O='/home/claude/b3d/v1/'; os.makedirs(O,exist_ok=True); SR=24000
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
L=[('01','n1','n1',0,None,1,.15,'','','माँ कहती है…|ज़मीन पर पैर मत रखना।|ज़मीन खा जाती है।'),
('02','n2','n2',0,None,1,.2,'','','जंगल के बीच, बाँसों पर|टँगा हमारा गाँव। यहाँ नीचे…|कोई नहीं उतरता'),
('03','n3a','n3',0,2.95,1,.1,'','','तीन साल पहले,|ज़मीन पापा को खा गई'),('03b','n3b','n3',3.2,5.6,1,.25,'','','बची तो बस…|उनकी टूटी चप्पल'),
('04','k4','k4',0,None,1.06,.8,'kaka','रस्सी काका','रस्सी पर चलो, बेटा।|रस्सी सबको… पकड़ के रखती है।'),
('05','n5','n5',0,2.7,1,.1,'','','उस रात, मुन्नी की गुड़िया|नीचे गिर गई'),('05','u5','u5',0,None,1,2.5,'munni','मुन्नी','मेरी गुड़िया!'),('05','g5','g5',0,None,1.12,4.3,'gopi','गोपी','डरपोक! रुक,|मैं लेकर आता हूँ!'),
('06','g6','g6',0,None,1,.25,'gopi','गोपी','देख! कुछ नहीं होता!'),
('07','n7','n7',0,6.2,1,.25,'','','तभी मैंने देखा… पूरा गाँव|चुपचाप गोपी को घूर रहा था|मुस्कुराते हुए'),
('08','n8','n8',0,3.6,1,.2,'','','सुबह… गोपी की खाट|ख़ाली थी'),('08','gm8','gm8',0,None,1,3.5,'gmaa','गोपी की माँ','गोपी को?|ज़मीन खा गई।'),
('09','n9','n9',0,4.25,1,.15,'','','उस रात मुझे नींद नहीं आई|तभी नीचे से आवाज़ आई…'),('09','p9a','p9',.2,1.3,1,4.35,'','','“बिट्टू…”'),
('10','p9b','p9',1.85,3.9,1,.0,'','','“ओ बिट्टू…”'),('10','n10','n10',0,None,1,1.9,'','','मैंने बाँसों के बीच से झाँका…'),
('11','b11','b11',0,.6,1,.1,'','बिट्टू','पापा?'),('11','p11a','p11',0,.42,.62,1.15,'','पापा','श्श्श…'),('11','p11b','p11',.62,None,.82,2.75,'papa','पापा','माँ को मत बताना'),
('12','m12','m12',0,None,.84,1.35,'maa','माँ','किससे बात कर रहा है… बेटा?')]
VO={}; out=[]
for sh,i,src,a,b,te,t0,sp,lab,tx in L:
    d=cut(src,i,a,b,te); out.append(dict(shot=sh,id=i,t=t0,d=round(d,2),lab=lab,tx=tx)); print(sh,i,'start',t0,'end',round(t0+d,2))
    if sp: VO.setdefault(sh,[]).append([O+i+'.wav',t0,sp])
print('cta',cut('cta','cta',0,3.6)); json.dump(VO,open('/home/claude/b3d/vo.json','w')); json.dump(out,open('/home/claude/b3d/lines1.json','w'),ensure_ascii=False)
