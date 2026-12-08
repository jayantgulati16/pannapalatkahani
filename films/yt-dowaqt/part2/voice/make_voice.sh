#!/bin/sh
# Part 2 voices (Gemini TTS; keys in /root/.gemini_key*, never committed). sh make_voice.sh [id ...]
T=${T:-/home/claude/tools/gemini_tts2.py}; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() { # id voice profile notes text
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 25; python3 $T "$1.wav" "$2" $M "$P"; }
  sleep 21
}
R35="Raghav, 34, an Indian quantum physicist telling his own story at night; deep, calm, tired, close to the microphone, grief under control"
R25="Raghav, a man whose 34-year-old mind just woke up inside his own 24-year-old body, ten years in the past; overwhelmed"
Y24="A 24-year-old Indian man who just woke up inside a stranger's older body in a cold basement; young voice, terrified, confused"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok n1 && say n1 Charon "$R35" "Style: quiet, haunted; the last question slow and heavy. Say ONLY these words. Pace: slow." "पुलिस ने कहा, दरवाज़ा जाम हो गया था। पर दस साल से एक सवाल मुझे सोने नहीं देता… वो दरवाज़ा… अंदर से बंद क्यों था?"
ok n2 && say n2 Charon "$R25" "Style: a trembling whisper, half crying, half laughing with relief. Say ONLY these words. Pace: slow." "कलाई पर कोई निशान नहीं था… मैं सच में वापस आ गया था।"
ok n3 && say n3 Charon "$R35" "Style: storyteller, low and tense. Say ONLY these words. Pace: medium." "और उधर, दस साल आगे… एक चौबीस साल का लड़का, एक अजनबी शरीर में जाग रहा था।"
ok y1 && say y1 Charon "$Y24" "Style: breathless, horrified whisper, looking at his own older face. Say ONLY these words." "ये… ये मैं हूँ?"
ok y2 && say y2 Charon "$Y24" "Style: panicked shout, voice cracking. Say ONLY these words." "तारा को क्या हुआ?!"
ok r1 && say r1 Charon "$R25" "Style: a broken, tearful whisper of his wife's name, full of love and disbelief that she is alive. Say ONLY this one word." "तारा…"
ok n4 && say n4 Charon "$R35" "Style: very quiet, suspense, pauses at the dots. Say ONLY these words. Pace: slow." "दस बजकर छह मिनट। दरवाज़ा… खुला था।"
