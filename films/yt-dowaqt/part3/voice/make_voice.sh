#!/bin/sh
# Part 3 voices (Gemini TTS; keys in /root/.gemini_key*, never committed). t1 + r1b reused from the acting test.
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
ok r1 && say r1 Charon "$RAG" "Style: breathless, urgent, begging, almost shouting, fast. Say ONLY these words." "तारा! अभी सब छोड़ दो, मेरे साथ बाहर चलो! दस बजकर पंद्रह मिनट पर इस रिएक्टर की मेन पाइप फटने वाली है!"
ok n1 && say n1 Charon "$R35" "Style: hushed, slow, a chill in the voice. Say ONLY these words. Pace: slow." "लैब में… एक अजीब सा सन्नाटा छा गया।"
ok t2 && say t2 Kore "$TAR" "Style: gentle, sad, a little smile, tears in the voice, slow. Say ONLY these words." "क्योंकि मैं दो हज़ार पच्चीस की तारा नहीं हूँ, राघव। मैं दो हज़ार पैंतालीस से आई हूँ… तुमसे भी दस साल आगे से।"
ok r2 && say r2 Charon "$RAG" "Style: disbelief turning into anguish, voice cracking on the last words. Say ONLY these words." "ये कैसे हो सकता है? तुम आज रात मर गई थीं! मैंने… मैंने तुम्हारी चिता को आग दी थी, तारा!"
ok t3 && say t3 Kore "$TAR" "Style: a broken smile, very soft, almost a whisper. Say ONLY these words. Pace: slow." "हाँ… पहली बार मैं मरी थी।"
ok t4 && say t4 Kore "$TAR" "Style: remembering, calm but heavy, clear. Say ONLY these words. Pace: medium-slow." "दस बजकर तेरह मिनट पर प्रेशर ओवरलोड हुआ। अगर कोई साठ सेकंड तक अंदर से वाल्व पकड़कर न रखता… तो पूरा शिमला राख हो जाता।"
ok t5 && say t5 Kore "$TAR" "Style: tears, quiet confession, pauses at the dots. Say ONLY these words. Pace: slow." "कोई हादसा नहीं था, राघव… मैंने खुद… दरवाज़ा अंदर से लॉक किया था।"
