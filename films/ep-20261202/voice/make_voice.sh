#!/bin/sh
# Gemini TTS lines for Ep 15 "आख़िरी मेट्रो (भाग 2)" (key in /root/.gemini_key or $GEMINI_API_KEY, never committed). Usage: sh make_voice.sh [id ...]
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
NAR="Narrator: a hushed Hindi horror storyteller, late at night in an empty metro, slow and chilling, every word clear"
ROH="Rohan: a 28-year-old office worker, exhausted after a long day"
AMMA="Amma: a frail old Indian woman in a white saree, soft, sad and strangely calm, like a voice from far away"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
BIT="Bittu: a 25-year-old young man, lonely on his birthday night, who suddenly finds his late mother's tiffin"
ok n1 && say n1 Sulafat "$NAR" "Style: mysterious recap, quiet. Pace: medium." "पिछले भाग में… आख़िरी मेट्रो में एक अम्मा… जो उतर नहीं सकती थीं।"
ok m1 && say m1 Gacrux "$AMMA" "Style: gentle, reassuring, soft and slow, with love. Pace: slow." "डरो मत बेटा… आज मेरे बेटे का जन्मदिन है।"
ok m2 && say m2 Gacrux "$AMMA" "Style: tender, a mother's pride. Pace: slow." "मैं उसके लिए उसकी पसंद की खीर लाई थी।"
ok n2 && say n2 Sulafat "$NAR" "Style: sad storytelling, remembering. Pace: medium-slow." "पाँच साल पहले… बिट्टू के जन्मदिन की रात… अम्मा इसी मेट्रो से खीर लेकर आ रही थीं।"
ok n3 && say n3 Sulafat "$NAR" "Style: heavy, sad, quiet. Pace: slow." "स्टेशन के बाहर एक हादसा हुआ… और वो कभी बिट्टू तक पहुँच नहीं पाईं।"
ok m3 && say m3 Gacrux "$AMMA" "Style: sad, pleading, holding back tears. Pace: slow." "हर साल वो उसी प्लेटफ़ॉर्म पर मेरा इंतज़ार करता है… ये टिफ़िन उसे दे देना बेटा।"
ok n4 && say n4 Sulafat "$NAR" "Style: soft, sad. Pace: medium-slow." "अगले स्टेशन पर… एक लड़का अकेला बैठा था… हाथ में एक छोटा सा केक।"
ok n5 && say n5 Sulafat "$NAR" "Style: quiet wonder, a little eerie. Pace: medium-slow." "रोहन मुड़ा… अम्मा जा चुकी थीं। सीट पर बस वो टिफ़िन रखा था… अभी भी गरम।"
ok b1 && say b1 Achird "$BIT" "Style: shocked, voice breaking, almost whispering. Pace: slow." "ये… ये तो माँ का टिफ़िन है… इस पर मेरा नाम…"
ok b2 && say b2 Achird "$BIT" "Style: crying softly, emotional, a broken smile. Pace: slow." "बिल्कुल माँ के हाथ जैसी ख़ुशबू है।"
ok r1 && say r1 Enceladus "$ROH" "Style: emotional, soft, a lump in the throat, calling his own mother. Pace: slow." "माँ… खाना खाया? कल घर आ रहा हूँ।"
ok n6 && say n6 Sulafat "$NAR" "Style: warm, gentle, the moral of the story. Pace: slow." "कुछ लोग स्टेशन पर नहीं उतरते… वो हमारे दिल में रह जाते हैं।"
ok n7 && say n7 Sulafat "$NAR" "Style: warm, inviting. Pace: medium." "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
