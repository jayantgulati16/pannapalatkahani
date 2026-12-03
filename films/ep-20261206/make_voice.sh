#!/bin/sh
# Gemini TTS lines for Ep 19 "Erase-X (भाग 2)" (key in /root/.gemini_key, never committed). Usage: sh make_voice.sh [id ...]
T=/home/claude/look25/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
cd "$(dirname "$0")"
say() {
  P="# AUDIO PROFILE: $3

### DIRECTOR'S NOTES
$4 Accent: natural Hindi (North India). Only speak the transcript below. Do not read these notes.

#### TRANSCRIPT
$5"
  python3 $T "$1.wav" "$2" $M "$P" || { sleep 25; python3 $T "$1.wav" "$2" $M "$P"; }
  sleep 6
}
NAR="Narrator: a Hindi storyteller, intimate and emotional, every word clear, fast and steady like a viral short"
AAR="Aarav: a 17-year-old Indian boy, an artist, panicking and emotional"
PAP="Papa: a 48-year-old Indian father with a deep heavy voice"
APP="Erase-X: a calm, emotionless female AI assistant voice from the year 2035"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok n1 && say n1 Sulafat "$NAR" "Style: tense recap, fast. Say ONLY these words. Pace: fast." "एक ऐप ने आरव को… उसके पापा की यादों से मिटा दिया था।"
ok x1 && say x1 Zephyr "$APP" "Style: flat, cold, robotic warning. Say ONLY these words. Pace: medium." "चेतावनी। जिस याद में गुस्सा था… उसी में फ़िक्र भी थी। गुस्से के साथ… आरव की हर याद मिट गई।"
ok a1 && say a1 Puck "$AAR" "Style: panic, breaking voice, almost crying. Say ONLY these words. Pace: fast." "नहीं… नहीं-नहीं-नहीं!"
ok p1 && say p1 Alnilam "$PAP" "Style: very polite and gentle, as if talking to a stranger boy in his house. Say ONLY these words. Pace: medium." "बेटा, मैं सैर पर जा रहा हूँ… जाते वक़्त दरवाज़ा बंद कर दीजिएगा।"
ok n2 && say n2 Sulafat "$NAR" "Style: urgent, a ticking clock. Say ONLY these words. Pace: fast." "आरव के पास सिर्फ़ पाँच मिनट थे।"
ok n3 && say n3 Sulafat "$NAR" "Style: soft, the voice breaking with emotion, slowing down at the end. Say ONLY these words. Pace: medium." "जिन पेंटिंग्स को आरव समझता था कि पापा ने फेंक दीं… वो सब यहाँ थीं। और सबसे ऊपर… कल रात वाली। टेप से जोड़ी हुई।"
ok p2 && say p2 Alnilam "$PAP" "Style: soft, tender, private, reading his own diary in his head, full of love. Say ONLY these words. Pace: slow." "मेरा बेटा बहुत बड़ा आर्टिस्ट बनेगा। बस उसे थोड़ा सख़्त बना रहा हूँ… ताकि दुनिया उसे तोड़ न सके।"
ok x2 && say x2 Zephyr "$APP" "Style: flat, calm, robotic. Say ONLY these words. Pace: medium." "रीस्टोर की क़ीमत… आपकी एक याद। कौन-सी?"
ok a2 && say a2 Puck "$AAR" "Style: determined through tears, quiet and sure. Say ONLY these words. Pace: medium." "जिस दिन मैंने ये ऐप डाउनलोड किया।"
ok p3 && say p3 Alnilam "$PAP" "Style: the old strict father again, loud and scolding, but warm underneath. Say ONLY these words. Pace: medium-fast." "आरव! फिर पेंटिंग? पढ़ाई कब करेगा?"
ok n4 && say n4 Sulafat "$NAR" "Style: warm, a smile in the voice. Say ONLY these words. Pace: medium." "डाँट में भी प्यार होता है।"
ok n5 && say n5 Sulafat "$NAR" "Style: warm, inviting. Say ONLY these words. Pace: medium." "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
