#!/bin/sh
# Gemini TTS lines for Ep 16 "शादी का अनजान मेहमान" (key in /root/.gemini_key or $GEMINI_API_KEY, never committed). Usage: sh make_voice.sh [id ...]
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
NAR="Narrator: a playful-spooky Hindi storyteller at a big Indian wedding, mysterious, every word clear"
RIN="Rinku: a 15-year-old Indian boy, the bride's younger brother, curious, a self-made detective"
BUA="Bua: a 50-year-old Indian aunty, loud, confident, knows-it-all, a little dismissive"
FUF="Fufa ji: a 55-year-old uncle from the groom's side, loud, jolly, shrugging it off"
UNC="Uncle: a 75-year-old mysterious old man in a black shawl, slow, calm, a little eerie but sweet, enjoying his food"
PAP="Papa: the bride's father, 55, warm, laughing loudly as he suddenly remembers"
ARGS="$*"
ok() { [ -z "$ARGS" ] && return 0; for w in $ARGS; do [ "$w" = "$1" ] && return 0; done; return 1; }
ok n1 && say n1 Sulafat "$NAR" "Style: creepy hook, a hushed mystery. Pace: medium." "हर फ़ोटो में ये आदमी है…"
ok r1 && say r1 Achird "$RIN" "Style: puzzled, suspicious, quick. Pace: medium-fast." "…पर ये है कौन?"
ok n2 && say n2 Sulafat "$NAR" "Style: mysterious, building suspense, listing. Pace: medium." "हल्दी में, मेहंदी में, जयमाला में… और नाम किसी को नहीं पता।"
ok r2 && say r2 Achird "$RIN" "Style: curious, whispering to his aunt. Pronounce शॉल clearly as shawl. Pace: medium." "बुआ, वो शॉल वाले अंकल कौन हैं?"
ok b1 && say b1 Kore "$BUA" "Style: dismissive, sure of herself, waving it off. Pace: medium." "लड़के वालों का होगा।"
ok f1 && say f1 Iapetus "$FUF" "Style: loud, jolly, shrugging. Say ONLY these four words, nothing more. Pace: medium." "लड़की वालों का होगा!"
ok r3 && say r3 Achird "$RIN" "Style: shocked, scared whisper rising to disbelief. Pace: medium." "ये… तीस साल पहले भी यहीं था?!"
ok u1 && say u1 Algenib "$UNC" "Style: slow, calm, a contented old man, almost a whisper, then a smile. Pace: slow." "बेटा… पनीर बहुत अच्छा बना है।"
ok p1 && say p1 Alnilam "$PAP" "Style: laughing, surprised, loud and happy. Pace: medium-fast." "अरे! ये तो मेरी शादी में भी खाना खा के गए थे!"
ok r4 && say r4 Achird "$RIN" "Style: confused, a bit scared, honest question. Pace: medium." "पर आप तीस साल में बदले क्यों नहीं?"
ok u2 && say u2 Algenib "$UNC" "Style: mischievous, wise, a little wink in the voice. Pace: slow." "शादी का खाना, बेटा… जवान रखता है।"
ok n3 && say n3 Sulafat "$NAR" "Style: spooky and amused, the moral with a wink. Pace: slow." "कुछ मेहमान बुलाए नहीं जाते… बस आ जाते हैं।"
ok n4 && say n4 Sulafat "$NAR" "Style: warm, inviting. Pace: medium." "अगली कहानी देखने के लिए… सब्सक्राइब और फ़ॉलो करो!"
