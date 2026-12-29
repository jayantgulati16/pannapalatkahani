#!/bin/sh
# धुंध का घर, भाग 1. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 20; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
R="27-year-old Indian man, soft low voice, telling a friend what happened that night, close to the microphone, natural Hindi"
say n1 Achird $A "[$R; quiet, dead serious, slow] पीछे मुड़कर मत देखना। पूरे रास्ते… बस यही एक बात माननी थी।"
say n2 Achird $A "[$R; calm, a little tired] नाम रोहन। फ़ोटो खींचना मेरा काम है। उस रात मुझे सुबह की पहली धूप से पहले… लैंसडौन पहुँचना था।"
say n8 Achird $A "[$R; hushed, uneasy] माइलस्टोन चवालीस। उसके बाद… कोई माइलस्टोन नहीं आया।"
say n10 Achird $A "[$R; shaken, breathless whisper] वो वहाँ थी। मैं क़सम खाता हूँ… वो वहीं थी।"
say n12 Achird $A "[$R; whispering, guilty, last word very slow] मैंने मुड़कर नहीं देखा। मैंने तो बस… शीशे में देखा।"
say r4 Achird $A "[27-year-old Indian man alone in his car; frustrated, tired, to himself] नहीं यार… अभी नहीं।"
say r6 Achird $A "[27-year-old Indian man talking through a car window in the rain; three separate sentences, a full two second pause after each: first worried question, then polite thanks, then puzzled] कोई दूसरा रास्ता? ... ... शुक्रिया, अंकल। ... ... सूरज? कौन सूरज?"
say r9 Achird $L "[27-year-old Indian man, puzzled, to himself, quiet] अट्ठानवे?"
G="50-year-old Indian forest guard from the hills of Garhwal, deep, heavy, slow, tired voice, standing in the rain"
say g1 Algenib $L "[$G; flat, official] आगे पहाड़ गिर गया है, साहब। शहर का रास्ता बंद है।"
say g2 Algenib $L "[$G; hesitates, then low] है… माइलस्टोन चवालीस से। जंगल के बीच से।"
say g3 Algenib $L "[$G; leaning close, a grave warning, very slow, almost pleading] एक बात मानना, साहब। रास्ते में कोई सूरज का नाम ले… तो पीछे मुड़कर मत देखना।"
say m11 Leda $L "[22-year-old Indian woman, ghostly fragile whisper, exhausted, a little hope in the question, very slow] सूरज… अंदर है क्या?"
say d3 Rasalgethi $L "[Indian radio newsreader, clear, formal] आज चौदह अक्टूबर है। पहाड़ों में भारी बारिश की चेतावनी।"
say d9 Rasalgethi $L "[Old Akashvani radio newsreader from the nineties, slow, very formal, clear] ये आकाशवाणी है। आज चौदह अक्टूबर… उन्नीस सौ अट्ठानवे।"

say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] पार्ट टू देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"

say s14 Enceladus $A "[a man's calm, sweet voice, low and very close to the ear, smiling, slow, every word perfectly clear, chilling] हाँ… अंदर हूँ।"
say r11 Achird $A "[27-year-old Indian man, terrified, one short stammer, low voice, every word clear] न… नहीं। यहाँ कोई सूरज नहीं है।"
say r13 Achird $A "[27-year-old Indian man, short breath out, small nervous laugh of relief, calming himself, every word clear] कोई नहीं है… कोई नहीं है।"
