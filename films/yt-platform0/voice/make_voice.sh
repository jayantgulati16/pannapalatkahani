#!/bin/sh
# Gemini TTS lines for YouTube Long #1 PLATFORM 0 (key in /root/.gemini_key, never committed). Usage: sh make_voice.sh [id ...]
T=/home/claude/tools/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() { # id voice profile notes text
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 20; python3 $T "$1.wav" "$2" $M "$P"; }
  sleep 5
}
NAR="Narrator: a young Indian man telling his own horror story late at night, low, close to the microphone, intimate, calm but haunted; something is slightly off about him"
VIK="Vicky: a 22-year-old Indian vlogger, loud, cheerful, cocky"
TTV="TT: a very tall ticket collector who is not human; deep, slow, hollow, emotionless"
MUM="Mummy: a warm Indian mother in her fifties"
GIR="A young woman trapped in a train coach, terrified, screaming for help"
KAL="A voice calling from the dark fog, friendly on the surface but wrong, drawn out, echoing"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok h1 && say h1 Charon "$NAR" "Style: hushed, mysterious, slow build. Say ONLY these words. Pace: medium." "प्लेटफ़ॉर्म नंबर ज़ीरो… वैसे तो कुछ स्टेशनों पर होता है। पर रात एक बजकर सत्रह मिनट वाला प्लेटफ़ॉर्म ज़ीरो… किसी टाइम-टेबल में नहीं है।"
ok h2 && say h2 Charon "$NAR" "Style: a quiet warning, tense. Say ONLY these words. Pace: medium." "अगर कभी तुम्हारी ट्रेन वहाँ रुके… तो नीचे मत उतरना। और अगर उतर गए… तो वहाँ लिखे तीन नियम कभी मत तोड़ना।"
ok h3 && say h3 Charon "$NAR" "Style: almost a whisper, chilling, a faint cold smile in the voice. Say ONLY these words. Pace: slow." "वरना तुम्हारी सीट पर… कोई और घर पहुँचेगा।"
ok n3a && say n3a Charon "$NAR" "Style: remembering, uneasy. Say ONLY these words. Pace: medium." "मैं दिल्ली से देहरादून जा रहा था। रात सवा एक बजे ट्रेन अचानक रुकी… बाहर एक सुनसान स्टेशन था। ना चायवाला, ना कोई मुसाफ़िर… बस एक पीली लाइट।"
ok v1 && say v1 Puck "$VIK" "Style: sleepy but cheerful, casual. Say ONLY these words, no yawning, no extra sounds. Pace: medium." "भाई, चाय मिलेगी क्या यहाँ?"
ok n3b && say n3b Charon "$NAR" "Style: tense, a sudden chill. Say ONLY these words. Pace: medium." "हम दोनों नीचे उतरे… और हमारे पीछे ट्रेन के सारे दरवाज़े एक साथ बंद हुए। ट्रेन बिना हॉर्न दिए… कोहरे में गायब हो गई।"
ok n4a && say n4a Charon "$NAR" "Style: confused, growing fear. Say ONLY these words. Pace: medium." "मेरे फ़ोन में नेटवर्क नहीं था। विकी के फ़ोन में भी एक बजकर सत्रह मिनट। स्टेशन की घड़ी भी वहीं अटकी थी… जैसे यहाँ समय आगे बढ़ना भूल गया हो।"
ok n4b && say n4b Charon "$NAR" "Style: hushed, careful. Say ONLY these words. Pace: medium." "स्टेशन मास्टर के केबिन पर ताला था। अंदर एक पुराना रजिस्टर खुला पड़ा था… नाम, समय, और एक कॉलम — 'लौटा?'"
ok n4c && say n4c Charon "$NAR" "Style: a frightened whisper. Say ONLY these words. Pace: slow." "और आख़िरी लाइन में… मेरा आधा लिखा नाम। स्याही अभी गीली थी।"
ok n5 && say n5 Charon "$NAR" "Style: focused, reading carefully. Say ONLY these words. Pace: medium." "पिलर पर एक पुराना रेलवे नोटिस था। तीन नियम… और नीचे एक छोटा सा नोट। मैंने जितना पढ़ पाया, उतना याद कर लिया — 'सिर्फ़ कोच नंबर ज़ीरो में चढ़ना।'"
ok v2 && say v2 Puck "$VIK" "Style: laughing, excited, mocking the danger. Say ONLY these words. Pace: fast." "भाई, ये तो कंटेंट है! 'हॉन्टेड प्लेटफ़ॉर्म के नियम' — मिलियन व्यूज़!"
ok k1 && say k1 Enceladus "$KAL" "Style: sing-song, drawn out, eerie. Say ONLY these words. Pace: slow." "विकी… विकी… इधर आ।"
ok r1 && say r1 Charon "$NAR" "Style: urgent, scared shout. Say ONLY these words, clearly. Pace: medium." "विकी… रुक! वहाँ मत जा!"
ok v3 && say v3 Puck "$VIK" "Style: curious, a little nervous. Say ONLY these words. Pace: medium." "हाँ? कौन है?"
ok v4 && say v4 Puck "$VIK" "Style: flat, too calm, no emotion at all, slightly slow. Say ONLY these words. Pace: slow." "चल भाई… ट्रेन आने वाली है।"
ok v5 && say v5 Puck "$VIK" "Style: a desperate, weak, crying whisper from far away. Say ONLY these words. Pace: slow." "रोहन… मत आना…"
ok n6 && say n6 Charon "$NAR" "Style: shaken, serious. Say ONLY these words. Pace: medium." "विकी ने नियम नंबर दो तोड़ा था। और जो लौटकर आया… वो विकी नहीं था। उस रात मुझे समझ आया — ये नियम मज़ाक नहीं थे।"
ok t1 && say t1 Algenib "$TTV" "Style: hollow, very deep, slow, clearly pronounced. Say ONLY these words. Pace: slow." "टिकट… दिखाओ।"
ok n7a && say n7a Charon "$NAR" "Style: breathless, terrified whisper. Say ONLY these words. Pace: medium." "मैंने अपनी नज़रें ज़मीन पर गड़ा दीं। पर उसके जूते… ज़मीन को छू ही नहीं रहे थे। और उसकी परछाईं का सिर नहीं था।"
ok n7b && say n7b Charon "$NAR" "Style: tempted, trembling whisper. Say ONLY these words. Pace: slow." "एक पल को मन किया ऊपर देखूँ… बस एक पल।"
ok m1 && say m1 Despina "$MUM" "Style: soft, loving, worried, gently calling her son. Say ONLY these words. Pace: slow." "रोहन… बेटा… इतनी रात को बाहर? ठंड लग जाएगी… इधर आ, मेरे पास बैठ।"
ok n8 && say n8 Charon "$NAR" "Style: holding back tears, whisper. Say ONLY these words. Pace: medium." "वो आवाज़ बिल्कुल मम्मी जैसी थी। मैंने मुँह पर हाथ दबा लिया… और बिना पलटे आगे बढ़ गया।"
ok g1 && say g1 Leda "$GIR" "Style: screaming, panicked. Say ONLY these words. Pace: fast." "बचाओ! कोई दरवाज़ा खोलो!"
ok n9a && say n9a Charon "$NAR" "Style: tense, fast heartbeat, building. Say ONLY these words. Pace: medium-fast." "एक बजकर सत्रह मिनट पर ट्रेन आई। सारे डिब्बे रोशनी से चमक रहे थे… सिवाय पीछे के दो डिब्बों के। नियम तीन — लाइट बंद वाला डिब्बा। और नोट में लिखा था — कोच नंबर ज़ीरो। मैंने नंबर देखा… ज़ीरो-ज़ीरो। और मैं चढ़ गया।"
ok n9b && say n9b Charon "$NAR" "Style: a cold whisper. Say ONLY these words. Pace: slow." "फिर दो ठंडे हाथों ने मेरे कंधे पकड़े… और सब काला हो गया।"
ok n10a && say n10a Charon "$NAR" "Style: calm, relieved, a little too calm. Say ONLY these words. Pace: medium." "सुबह पौने सात बजे… मैं सही-सलामत देहरादून पहुँच गया।"
ok n10b && say n10b Charon "$NAR" "Style: quiet, slow. Say ONLY these words. Pace: slow." "रास्ते में एक सुरंग आई…"
ok m2 && say m2 Despina "$MUM" "Style: happy, scolding the dog lightly. Say ONLY these words. Pace: medium." "अरे ब्रूनो! रोहन है, पहचाना नहीं?"
ok m3 && say m3 Despina "$MUM" "Style: surprised, puzzled, half-joking. Say ONLY these words. Pace: medium." "तू तो चाय में चीनी लेता ही नहीं था…"
ok r2 && say r2 Charon "$NAR" "Style: warm, smiling, but hollow. Say ONLY these words. Pace: slow." "अब लेने लगा हूँ, मम्मी।"
ok n12a && say n12a Charon "$NAR" "Style: the mask drops: cold, calm, amused. Say ONLY these words. Pace: slow." "अब तक मैं 'मैं' कह रहा था… आदत हो गई है। उसकी सारी यादें अब मेरी हैं।"
ok n12b && say n12b Charon "$NAR" "Style: cold, matter-of-fact. Say ONLY these words. Pace: medium." "सच ये है — रोहन ने तीनों नियम माने थे। बस उस नोट पर चिपके कचरे ने एक नंबर छुपा दिया था। बचने का रास्ता डिब्बा ज़ीरो-वन था… और वो ज़ीरो-ज़ीरो में चढ़ गया।"
ok n12c && say n12c Charon "$NAR" "Style: chilling, slow, a quiet smile. Say ONLY these words. Pace: slow." "असली रोहन… आज भी प्लेटफ़ॉर्म ज़ीरो पर है। और मैं? मैं उसकी शक्ल में… घर आ गया।"
ok w1 && say w1 Kore "$MUM" "Style: a mother softly calling her daughter from the dark, too sweet, drawn out, eerie. Say ONLY these words. Pace: slow." "निशा… बेटा… इधर आ।"
ok n14 && say n14 Charon "$NAR" "Style: calm, a cold smile. Say ONLY these words. Pace: medium." "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
# ---- extra scenes (Jayant 4 Dec: "jesa tume thek lage kro" -> all four)
TIW="Station Master Tiwari: a tired, grave Indian railway station master in his late fifties, 1987, writing by lantern light"
ok nf1 && say nf1 Charon "$NAR" "Style: telling an old secret, hushed, slow build. Say ONLY these words. Pace: medium." "उन्नीस सौ सत्तासी। उसी स्टेशन पर स्टेशन मास्टर तिवारी की ड्यूटी थी। एक रात उनके सामने चौदह लोग उतरे… और सुबह सिर्फ़ तीन लौटे।"
ok tw1 && say tw1 Iapetus "$TIW" "Style: muttering to himself while writing, heavy with guilt, determined. Say ONLY these words. Pace: slow." "जो भी यहाँ उतरे… वो ये नियम पढ़ ले। किसी एक को भी बचा सकूँ… तो बहुत है।"
ok nf2 && say nf2 Charon "$NAR" "Style: quiet, ominous. Say ONLY these words. Pace: slow." "उस रात के बाद… तिवारी जी भी कभी घर नहीं लौटे।"
ok v6 && say v6 Puck "$VIK" "Style: energetic vlogger going live, loud, fun. Say ONLY these words. Pace: fast." "हैलो दोस्तों! लाइव आ गए हैं… प्लेटफ़ॉर्म नंबर ज़ीरो से! देखो, कोई नहीं है यहाँ।"
ok v7 && say v7 Puck "$VIK" "Style: reading comments, laughing them off, a tiny bit nervous at the end. Say ONLY these words. Pace: medium-fast." "लोग लिख रहे हैं… 'भाई पीछे देख'… अरे यार, पीछे कुछ नहीं है!"
ok nv1 && say nv1 Charon "$NAR" "Style: tense, low. Say ONLY these words. Pace: medium." "पर कमेंट्स रुक ही नहीं रहे थे… और हर कमेंट में एक ही बात थी।"
ok t2 && say t2 Algenib "$TTV" "Style: hollow, very deep, slow, a single question. Say ONLY this word. Pace: very slow." "नाम…?"
ok nt1 && say nt1 Charon "$NAR" "Style: frightened whisper, as if his mouth moves by itself. Say ONLY these words. Pace: slow." "नियम में ये सवाल नहीं था। मेरा मुँह अपने आप खुलने लगा…"
ok nt2 && say nt2 Charon "$NAR" "Style: whisper, realisation, holding breath. Say ONLY these words. Pace: medium." "फिर मुझे रजिस्टर याद आया… मेरा आधा लिखा नाम। मैंने होंठ दबा लिए… और चुप रहा।"
ok nh1 && say nh1 Charon "$NAR" "Style: calm, a little too calm. Say ONLY these words. Pace: medium." "उस रात घर में सब सो गए… सिवाय ब्रूनो के।"
ok mh1 && say mh1 Despina "$MUM" "Style: sleepy, worried whisper at night. Say ONLY these words. Pace: slow." "रोहन…? इतनी रात को अंधेरे में क्या कर रहा है, बेटा?"
ok rh1 && say rh1 Charon "$NAR" "Style: soft, cold, without turning around. Say ONLY these words. Pace: slow." "कुछ नहीं, मम्मी… बस ख़ुद को देख रहा था।"
ok nh2 && say nh2 Charon "$NAR" "Style: chilling whisper. Say ONLY these words. Pace: slow." "आईने में मेरी परछाईं… एक पल… देर से मुड़ी।"
# ---- LIVE logic fix (Jayant 4 Dec: "Network nhi hai. Toh Vicky live kese kr pa rahaa hai")
ok v8 && say v8 Puck "$VIK" "Style: the smile fades, confused, uneasy, quieter. Say ONLY these words. Pace: medium." "एक मिनट… यहाँ तो नेटवर्क ही नहीं है… फिर ये लाइव देख कौन रहा है?"
ok nv2 && say nv2 Charon "$NAR" "Style: cold whisper, a chilling realisation. Say ONLY these words. Pace: slow." "और कमेंट करने वालों के नाम… वही थे, जो उस रजिस्टर में लिखे थे।"
# ---- Bruno scene (Jayant 4 Dec: Bruno barks, tries to bite, Mummy scolds and ties him)
ok m4 && say m4 Despina "$MUM" "Style: shocked, scolding the dog sharply, loud. Say ONLY these words. Pace: fast." "ब्रूनो! चुप! बस कर!"
ok m5 && say m5 Despina "$MUM" "Style: puzzled, a little embarrassed, worried, half-laughing to her son. Say ONLY these words. Pace: medium." "पता नहीं आज ब्रूनो को तुझे देखकर क्या हो गया है…"
# ---- Jayant 5 Dec: mirror reveal + crowded morning train
CHW="Chaiwala: a tea seller walking through an Indian train coach in the morning, sing-song call"
ok mh2 && say mh2 Despina "$MUM" "Style: sleepy, worried, soft, at night. Say ONLY these words. Pace: slow." "रोहन…? सब ठीक है ना, बेटा?"
ok rh2 && say rh2 Charon "$NAR" "Style: calm, flat, a cold smile, too quick. Say ONLY these words. Pace: medium." "हाँ, मम्मी।"
ok cw1 && say cw1 Fenrir "$CHW" "Style: loud, cheerful, sing-song street call. Say ONLY these words. Pace: medium." "चाय… चाय… गरम चाय!"
# ---- mirror reveal rework (Jayant 5 Dec)
ok m6 && say m6 Despina "$MUM" "Style: sleepy, worried whisper at night, gentle. Say ONLY these words. Pace: slow." "रोहन…? इतनी रात को अंधेरे में… सब ठीक है न, बेटा?"
ok r3 && say r3 Charon "$NAR" "Style: soft, warm on the surface, hollow underneath. Say ONLY these words. Pace: slow." "हाँ, मम्मी।"
