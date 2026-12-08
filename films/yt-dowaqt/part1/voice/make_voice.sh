#!/bin/sh
# Part 1 voices (Gemini TTS; key in /root/.gemini_key, never committed). sh make_voice.sh [id ...]
T=/home/claude/tools/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() { # id voice profile notes text
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 20; python3 $T "$1.wav" "$2" gemini-3.1-flash-tts-preview "$P"; }
  sleep 4
}
R35="Raghav, 34, an Indian quantum physicist telling his own story at night in a cold basement; deep, calm, tired, close to the microphone, grief under control"
R25="Raghav, 24, a young Indian man watching a lab explode with his wife inside"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok v1 && say v1 Charon "$R25" "Style: SHOUTING at the top of his voice, a long desperate scream across a corridor, terrified, stretching the last vowel. Say ONLY this one word, once, very loud. No other sounds." "ता-राआआ!!"
ok v2 && say v2 Charon "$R35" "Style: quiet, heavy, a long pause at the dots. Say ONLY these words. Pace: slow." "दस साल पहले, इसी रात… मैंने अपनी बीवी को खोया था। आज रात… मैं उसे वापस लाने जा रहा हूँ।"
ok v3 && say v3 Charon "$R35" "Style: a calm scientist, a little bitter, then dark at the end. Say ONLY these words. Pace: medium." "लोग सोचते हैं, टाइम मशीन में शरीर पीछे जाता है। झूठ। एक सेकंड भी पीछे गए, तो धरती तीस किलोमीटर आगे निकल जाएगी… और तुम स्पेस में गिर के मर जाओगे।"
ok v4 && say v4 Charon "$R35" "Style: quiet pride, slow. Say ONLY these words. Pace: slow." "इसलिए मैंने शरीर नहीं… सिर्फ़ यादें भेजने वाली मशीन बनाई।"
ok v5 && say v5 Charon "$R35" "Style: reverent, explaining his machine, pauses at the dots. Pronounce क्षण clearly as kshan. Say ONLY these words. Pace: medium-slow." "क्षण… सेतु। सिर्फ़ बारह मिनट। दो हज़ार पैंतीस का मैं… अपने चौबीस साल के शरीर में। और दो हज़ार पच्चीस का मैं… यहाँ, इस ठंडे बेसमेंट में।"
ok v6 && say v6 Charon "$R35" "Style: soft, almost a smile. Say ONLY these words. Pace: slow." "जाने से पहले… मैंने अपने ही लिए एक नोट लिखा।"
ok v7 && say v7 Charon "$R35" "Style: reading his own handwritten note, gentle and steady, like talking to his younger self. Say ONLY these words. Pace: slow." "मैं दो हज़ार पैंतीस का तुम हूँ। घबराना मत। दरवाज़ा मत खोलना… किसी फ़ाइल को हाथ मत लगाना। मैं तारा को बचाकर लौट रहा हूँ।"
ok v8 && say v8 Charon "$R35" "Style: a whisper full of hope and fear, to his wife who is not there. Say ONLY these words. Pace: slow." "रुको, तारा… मैं आ रहा हूँ।"
TAR="Tara, 24, an Indian woman scientist trapped behind a burning lab door, looking at her husband through the glass for the last time; she is at peace with her choice"
ok tj && say tj Kore "$TAR" "Style: a soft broken whisper through tears, loving, a tiny sad smile, very slow, as if saying goodbye. Say ONLY these words. No other sounds." "जाओ… राघव।"
ok v1b && say v1b Charon "$R25" "Style: sobbing, voice breaking, quiet after a scream, begging. Say ONLY these words. Pace: slow." "तारा… नहीं… नहीं…"
