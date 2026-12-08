#!/bin/sh
# Part 4 voices (Gemini TTS; keys in /root/.gemini_key*, never committed).
T=/home/claude/tools/gemini_tts2.py
cd "$(dirname "$0")"
say() { # id voice profile notes text
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" gemini-3.8-flash-tts "$P" || python3 $T "$1.wav" "$2" gemini-3.1-flash-tts-preview "$P" || python3 /home/claude/tools/gemini_tts.py "$1.wav" "$2" gemini-3.1-flash-tts-preview "$P"
  sleep 22
}
RAG="Raghav, an Indian man whose 34-year-old mind is inside his 24-year-old body, desperate to save his wife from an explosion in eight minutes"
R35="Raghav, 34, telling his own story; deep, calm, close to the microphone"
TAR="Tara, an Indian woman scientist; inside her young body is her own 44-year-old mind from the year 2045; she carries twenty years of grief; soft, calm, trembling, close to the microphone"

ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok t1 && say t1 Kore "$TAR" "Style: remembering a wound, tears, slow and quiet. Say ONLY these words." "पर फिर तुम दो हज़ार पैंतीस से वापस आए… बिल्कुल आज की तरह। तुमने मुझे ज़बरदस्ती बाहर धकेला… और खुद अंदर जल गए।"
ok t2 && say t2 Kore "$TAR" "Style: hollow, exhausted grief, then a small determination at the end. Say ONLY these words. Pace: slow." "उस टाइमलाइन में मैं बीस साल तक तुम्हारे बिना… ज़िंदा लाश बनकर जीती रही। और फिर मैंने वही क्षण-सेतु बनाया… ताकि तुम्हें बाहर निकाल सकूँ।"
ok r1 && say r1 Charon "$RAG" "Style: fierce, desperate, shouting over an alarm, grabbing her hand. Say ONLY these words." "अगर मैं पहले तुम्हें बचा चुका हूँ, तो आज फिर वही करूँगा! तुम बाहर जाओ, तारा!"
ok t3 && say t3 Kore "$TAR" "Style: angry and crying at once, voice breaking, loud. Say ONLY these words." "पागल हो गए हो?! तुम मुझे बचाओगे तो मैं बीस साल अकेली रहूँगी… मैं तुम्हें बचाऊँगी तो तुम दस साल अकेले रहोगे! हम दोनों हमेशा इसी रात में क़ैद रहेंगे!"
ok r2 && say r2 Charon "$RAG" "Style: shouting over a loud alarm and hissing steam, panicked. Say ONLY these words." "तो रास्ता क्या है, तारा?! किसी एक को तो वाल्व पकड़ना पड़ेगा, वरना पूरा शहर मर जाएगा!"
ok t4 && say t4 Kore "$TAR" "Style: suddenly calm and focused, steady, gentle authority. Say ONLY these words. Pace: medium." "इसीलिए मैं दो हज़ार पैंतालीस से आई हूँ, राघव। इस रिएक्टर को रोकने के लिए एक उल्टा क्वांटम पल्स चाहिए… और वो एनर्जी हमारे अंदर है।"
ok t5 && say t5 Kore "$TAR" "Style: tender, a little proud, tears and a smile. Say ONLY these words. Pace: medium-slow." "मैं अकेली आती तो एनर्जी आधी पड़ जाती। इसलिए मैंने ठीक उसी सेकंड छलांग लगाई… जब तुम लगाने वाले थे। ताकि हम दोनों के पुल… इस कमरे में मिल सकें।"
ok n1 && say n1 Charon "$R35" "Style: quiet storyteller, hope and then a chill. Say ONLY these words. Pace: slow." "उस पल मुझे उम्मीद दिखी… पर मुझे नहीं पता था, उस उम्मीद की क़ीमत क्या थी।"
