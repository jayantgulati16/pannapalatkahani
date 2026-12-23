#!/bin/sh
# Gemini TTS lines for Ep 22 "ठंडा बुर्ज" (Chaar Sahibzade). Key in /root/.gemini_key or $GEMINI_API_KEY (never committed). Usage: sh make_voice.sh [id ...]
# Only Ansh, Dadaji and the narrator speak. The Sahibzade, Guru Ji and Mata Gujri Ji are never voiced.
T=/home/claude/tools/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() { # id voice persona style text
  P="[$3; $4] $5"  # inline style tag: the 3.8 TTS model reads markdown/notes prompts aloud (23 Dec)
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 20; python3 $T "$1.wav" "$2" $M "$P"; }
  sleep 6
}
ANSH="small 8-year-old boy"
DADA="old grandfather, deep warm voice"
NAR="warm storyteller"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok a1 && say a1 Leda "$ANSH" "a sleepy, grumpy little boy whining from inside his quilt, quick" "इतनी ठंड में… मैं गुरुद्वारे नहीं जाऊँगा!"
ok d1 && say d1 Charon "$DADA" "calm, loving, a quiet smile, then serious on the last words, slow" "जिस उम्र में तुम रज़ाई से नहीं निकलते… उस उम्र में दो बच्चों ने एक बादशाह को ‘ना’ कह दिया था।"
ok h2 && say h2 Charon "$DADA" "proud and grave, like an old soldier remembering, unhurried" "चमकौर की गढ़ी में… गुरु जी के दो बड़े साहिबज़ादे — अठारह और चौदह साल के — हज़ारों की फ़ौज के सामने उतर गए।"
ok h3 && say h3 Charon "$DADA" "soft, heavy, the voice drops, slow" "उधर दो छोटे साहिबज़ादे, दादी माँ गुजरी जी के साथ… सरहिंद के ठंडे बुर्ज में क़ैद थे।"
ok h4 && say h4 Charon "$DADA" "hushed, feeling the cold, then tender gratitude on the last sentence, slow" "न कंबल, न आग… बस बर्फ़ जैसी हवा। बाबा मोती राम मेहरा चुपके से उनके लिए गरम दूध लाए।"
ok h5 && say h5 Charon "$DADA" "firm, a little bitter at the bribe, slow on the condition, unhurried" "अगले दिन दरबार में… सोना, जागीरें, सब कुछ दिया गया… शर्त एक थी — धर्म छोड़ दो।"
ok h6 && say h6 Charon "$DADA" "quiet pride growing, strong and proud on the last words, unhurried" "दरवाज़ा छोटा रखा गया, ताकि सिर झुके… पर उन्होंने पहले पैर आगे रखे — सिर नहीं झुकाया।"
ok h7 && say h7 Charon "$DADA" "heavy with pain, almost a whisper, very slow" "उन्हें ज़िंदा दीवार में चिनवा दिया गया…"
ok h7b && say h7b Charon "$DADA" "the voice breaks with emotion, a slight tremble, very slow, holding back tears, very slowly" "वो सिर्फ़ नौ और छह साल के थे।"
ok h8 && say h8 Charon "$DADA" "reverent, quietly amazed, steady again, slow" "उनके अंतिम संस्कार के लिए दीवान टोडर मल ने सोने की मोहरें खड़ी करके ज़मीन ख़रीदी — दुनिया की सबसे महँगी ज़मीन।"
ok d9 && say d9 Charon "$DADA" "looking at his grandson's tiny shoes; tender, a soft catch in the throat, almost a whisper, very slow" "उनके जूते भी… बस इतने ही छोटे थे।"
ok a2 && say a2 Leda "$ANSH" "a little boy who has been crying, sniffling, small but brave and determined, slow" "दादाजी… चलो, गुरुद्वारे चलते हैं।"
ok n1 && say n1 Sulafat "$NAR" "gentle, warm, respectful, not salesy, unhurried" "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
