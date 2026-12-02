#!/bin/sh
# Gemini TTS lines for Ep 17 "दादाजी typing…" (key in /root/.gemini_key or $GEMINI_API_KEY, never committed). Usage: sh make_voice.sh [id ...]
T=/home/claude/tools/gemini_tts.py; M=${M:-gemini-3.8-flash-tts}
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
NAR="Narrator: a hushed Hindi storyteller late at night, mysterious and tender, every word clear"
PIN="Pinky: a 17-year-old Indian girl, scared, awake at 2 AM in her room"
PAP="Papa: a 50-year-old Indian father, irritated and loud at the breakfast table"
MUM="Mummy: a 45-year-old Indian mother, frightened, almost whispering"
BUA="Bua: a loud 50-year-old Indian aunty, panicking on the phone to a priest"
DAD="Dadi: a 75-year-old Indian grandmother, soft, slow, loving, a little sad, smiling through it"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok n1 && say n1 Sulafat "$NAR" "Style: creepy hook, hushed, a real question. Say ONLY these words. Pace: medium." "दादाजी को गए दो साल हो गए… तो फ़ैमिली ग्रुप पर वो टाइपिंग क्यों दिख रहे हैं?"
ok k1 && say k1 Leda "$PIN" "Style: frightened whisper, reading a message aloud. Say ONLY these words. Pace: medium." "छत का दरवाज़ा… खुला है?"
ok a1 && say a1 Orus "$PAP" "Style: angry, loud, banging the table. Say ONLY these words. Pace: medium-fast." "जिसने भी ये मज़ाक किया है… सच बता दो!"
ok m1 && say m1 Despina "$MUM" "Style: scared whisper. Say ONLY these words. Pace: medium." "हे भगवान…"
ok b1 && say b1 Aoede "$BUA" "Style: panicking, loud, on the phone. Say ONLY these words. Pace: fast." "पंडित जी! भूत ग्रुप में आ गया!"
ok d1 && say d1 Vindemiatrix "$DAD" "Style: soft, tender, a sad little smile. Say ONLY these words. Pace: slow." "इनकी आवाज़ तो नहीं है… पर इनका नंबर तो है।"
ok d2 && say d2 Vindemiatrix "$DAD" "Style: gentle, remembering with love. Say ONLY these words. Pace: slow." "वो रोज़ रात छत का दरवाज़ा देखते थे… अब मैं देख लेती हूँ।"
ok n2 && say n2 Sulafat "$NAR" "Style: soft and eerie, a smile in the voice. Say ONLY these words. Pace: slow." "कुछ लोग ग्रुप से लेफ़्ट नहीं होते…"
ok n3 && say n3 Sulafat "$NAR" "Style: warm, inviting. Say ONLY these words. Pace: medium." "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
