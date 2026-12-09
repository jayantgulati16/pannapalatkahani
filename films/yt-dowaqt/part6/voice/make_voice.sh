#!/bin/sh
# Part 6 voices (Gemini TTS; keys in /root/.gemini_key*, never committed).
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
R25="Raghav, a 24-year-old Indian scientist who just woke up in his lab, confused, gentle, his face wet with tears he cannot explain"
T25="Tara, a 24-year-old Indian woman scientist, gentle, a little confused, tears she cannot explain, warm"
ok d1 && say d1 Charon "$R25" "Style: soft, confused, a small breathy laugh. Say ONLY these words." "अरे… मैं तो कॉफ़ी लेने गया था ना? मैं अंदर कब आया?"
ok d2 && say d2 Kore "$T25" "Style: looking at a monitor, relieved, soft, a little puzzled. Say ONLY these words." "पता नहीं… शायद एक माइनर सर्ज आया था, और ऑटो-स्टेबलाइज़र ने खुद ही संभाल लिया। हम दोनों ठीक हैं।"
ok n1 && say n1 Charon "$R35" "Style: tender storyteller, slow, warm, pauses at the dots. Say ONLY these words." "दोनों के चेहरे आँसुओं से भीगे थे। कोई हादसा नहीं हुआ था… फिर भी सीने में एक अजीब सा बोझ हल्का होने का एहसास था… जैसे सदियों बाद कोई अपना मिल गया हो।"
ok d3 && say d3 Charon "$R25" "Style: very soft, wondering, loving. Say ONLY these words. Pace: slow." "पता नहीं क्यों, तारा… पर आज तुम्हें देखकर ऐसा लग रहा है, जैसे मैंने तुम्हें बहुत सालों बाद देखा है।"
ok d4 && say d4 Kore "$T25" "Style: wiping tears, smiling, soft, a little laugh. Say ONLY these words. Pace: slow." "अजीब बात है… मुझे भी बिल्कुल ऐसा ही लग रहा है।"
OUT="The storyteller of the Hindi story channel Panna Palat, warm, friendly, smiling, talking directly to the viewer"
ok o1 && say o1 Charon "$OUT" "Style: warm and friendly outro, a smile in the voice, clear, not rushed. Say ONLY these words." "कहानी अच्छी लगी हो, तो चैनल को सब्सक्राइब और फ़ॉलो करना मत भूलना… ऐसी ही और बहुत सारी कहानियाँ आपका इंतज़ार कर रही हैं। मिलते हैं… अगले पन्ने पर।"
