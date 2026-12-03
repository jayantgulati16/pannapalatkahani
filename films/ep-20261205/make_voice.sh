#!/bin/sh
# Gemini TTS lines for Ep 18 "Erase-X (भाग 1)" (key in /root/.gemini_key, never committed). Usage: sh make_voice.sh [id ...]
T=/home/claude/look25/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() { # id voice profile notes text
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 20; python3 $T "$1.wav" "$2" $M "$P"; }
  sleep 6
}
NAR="Narrator: a Hindi storyteller, intimate and emotional, every word clear, fast and steady like a viral short"
AAR="Aarav: a 17-year-old Indian boy, an artist, hurt and emotional"
PAP="Papa: a 48-year-old strict Indian father with a deep heavy voice"
APP="Erase-X: a calm, emotionless female AI assistant voice from the year 2035"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok p1 && say p1 Alnilam "$PAP" "Style: furious, shouting while tearing a painting. Say ONLY these words. Pace: fast." "इससे घर नहीं चलता! पढ़ाई पर ध्यान दो!"
ok n1 && say n1 Sulafat "$NAR" "Style: sad, tender. Say ONLY these words. Pace: medium-fast." "आरव सत्रह साल का था… और पापा को उसकी हर पेंटिंग बेकार लगती थी।"
ok n2 && say n2 Sulafat "$NAR" "Style: mysterious, building curiosity. Say ONLY these words. Pace: medium-fast." "साल दो हज़ार पैंतीस। उसी रात आरव के फ़ोन पर एक ऐप आया… इरेज़-एक्स। किसी के भी दिमाग़ से, कोई भी याद… एक क्लिक में मिटा दो।"
ok a1 && say a1 Puck "$AAR" "Style: choked voice, tears, angry and hurt, typing slowly. Say ONLY these words. Pace: slow." "पापा के दिमाग़ से… उनका सारा गुस्सा मिटा दो।"
ok x1 && say x1 Zephyr "$APP" "Style: flat, calm, robotic. Say ONLY these words. Pace: medium." "पुष्टि करें?"
ok n3 && say n3 Sulafat "$NAR" "Style: hushed, eerie wonder. Say ONLY these words. Pace: medium." "नीली रोशनी पूरे घर में फैल गई…"
ok n4 && say n4 Sulafat "$NAR" "Style: light, a little surprised, morning calm. Say ONLY these words. Pace: medium-fast." "अगली सुबह पापा बिल्कुल शांत थे। ना डाँट… ना गुस्सा।"
ok a2 && say a2 Puck "$AAR" "Style: happy, hopeful, a little shy. Say ONLY these words. Pace: medium." "गुड मॉर्निंग पापा!"
ok p2 && say p2 Alnilam "$PAP" "Style: very polite and gentle, confused, as if talking to a stranger boy. Say ONLY these words. Pace: medium." "माफ़ कीजिएगा बेटा… आप कौन हैं? और हमारे घर में क्या कर रहे हैं?"
ok n5 && say n5 Sulafat "$NAR" "Style: chilling, slow, a real question. Say ONLY these words. Pace: slow." "आरव ने पापा का गुस्सा मिटाया था… या ख़ुद को?"
ok n6 && say n6 Sulafat "$NAR" "Style: warm, inviting. Say ONLY these words. Pace: medium." "भाग 2 देखने के लिए… फ़ॉलो और सब्सक्राइब करो!"
