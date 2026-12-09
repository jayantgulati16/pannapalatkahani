#!/bin/sh
# Part 5 voices (Gemini TTS; keys in /root/.gemini_key*, never committed).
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
ok r1 && say r1 Charon "$RAG" "Style: hope fading into realization, voice breaking, slow. Say ONLY these words." "एक मिनट, तारा… अगर हमने बारह मिनट पूरे होने से पहले ही अपना पुल रिएक्टर में तोड़ दिया… तो दो हज़ार पैंतीस का मैं… और दो हज़ार पैंतालीस की तुम… हमारा क्या होगा?"
ok t1 && say t1 Kore "$TAR" "Style: eyes closed, a soft whisper full of love and acceptance, slow. Say ONLY these words." "हम दोनों मिट जाएँगे, राघव। न कभी वो दो हज़ार पैंतीस आएगा, जिसमें तुमने मेरे बिना दस साल गुज़ारे… न वो दो हज़ार पैंतालीस, जिसमें मैंने तुम्हारे बिना बीस साल काटे।"
ok t2 && say t2 Kore "$TAR" "Style: whisper, tears, a gentle sad smile, slow. Say ONLY these words." "हमारी सारी यादें, हमारा इंतज़ार… आज रात की ये मुलाक़ात… सब हमेशा के लिए मिट जाएगा। और दो हज़ार पच्चीस के हम दोनों को… कभी पता भी नहीं चलेगा।"
ok r2 && say r2 Charon "$RAG" "Style: smiling through tears, tender, peaceful, slow. Say ONLY these words." "चलो अच्छा है… कम से कम दो हज़ार पच्चीस वाले हम दोनों को वो दर्द तो नहीं झेलना पड़ेगा। उन्हें हमारी यादों की ज़रूरत नहीं… उन्हें बस एक-दूसरे की ज़रूरत है।"
ok t3 && say t3 Kore "$TAR" "Style: a warm smile with tears, very soft, a final goodbye. Say ONLY these words." "अलविदा… दो हज़ार पैंतीस वाले राघव।"
ok r3 && say r3 Charon "$RAG" "Style: a warm, broken goodbye, smiling, very soft. Say ONLY these words." "अलविदा… दो हज़ार पैंतालीस वाली तारा।"
ok n1 && say n1 Charon "$R35" "Style: soft, reverent storyteller, slow, pauses at the dots. Say ONLY these words." "दो अलग भविष्य, दो अलग दर्द… आज एक ही रात में मिलकर एक-दूसरे को ख़त्म कर रहे थे। एक शांत, गहरा नीला धमाका हुआ… बिना किसी आग के, बिना किसी शोर के।"
ok n2 && say n2 Charon "$R35" "Style: hushed, peaceful, final, slow. Say ONLY these words." "सायरन बंद हो गए। लाल बत्ती बुझकर हरी हो गई। और दस बजकर चौदह मिनट पर… दो हज़ार पैंतीस और दो हज़ार पैंतालीस… दोनों हमेशा के लिए ग़ायब हो गए।"
