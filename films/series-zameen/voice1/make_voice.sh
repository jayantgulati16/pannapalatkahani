#!/bin/sh
# Ep 24 ज़मीन मत छूना P1. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 25; python3 $T $id.wav $v $m "$1"; }; sleep 6; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
B="10-year-old Indian village boy telling a scary secret, close to the microphone"
say n1 Leda $A "[$B; hushed and tense, steady pace, last words slower and colder] माँ कहती है… ज़मीन पर पैर मत रखना। ज़मीन खा जाती है।"
say n2 Leda $A "[$B; quiet, brisk pace] जंगल के बीच, बाँसों पर टँगा है हमारा गाँव। यहाँ नीचे… कोई नहीं उतरता।"
say n3 Leda $A "[$B; sad, soft, brisk pace] तीन साल पहले, ज़मीन पापा को खा गई। बची तो बस… उनकी टूटी चप्पल।"
say n5 Leda $A "[$B; worried, quick] उस रात, मुन्नी की गुड़िया नीचे गिर गई।"
say n7 Leda $A "[$B; whispering in growing dread, last two words slow] तभी मैंने देखा… पूरा गाँव चुपचाप गोपी को घूर रहा था। मुस्कुराते हुए।"
say n8 Leda $A "[$B; stunned and quiet] सुबह… गोपी की खाट ख़ाली थी।"
say n9 Leda $A "[$B; very quiet, scared, brisk pace] उस रात मुझे नींद नहीं आई। तभी नीचे से… आवाज़ आई।"
say n10 Leda $A "[$B; whispering, holding his breath] मैंने बाँसों के बीच से झाँका…"
say b11 Leda $A "[10-year-old Indian boy; shocked whisper, trembling, hopeful] पापा?"
say k4 Algenib $L "[very old Indian village man, gravelly; gentle but unsettling, slow] रस्सी पर चलो, बेटा। रस्सी सबको… पकड़ के रखती है।"
say u5 Zephyr $L "[small 6-year-old Indian girl; screaming in panic as her doll falls, voice breaking] मेरी गुड़िया!"
say g5 Puck $L "[cocky 11-year-old Indian boy with a high child voice; excited, laughing, shouting] डरपोक! रुक, मैं लेकर आता हूँ!"
say g6 Puck $L "[cocky 11-year-old Indian boy; shouting up happily from far below, laughing] देख! कुछ नहीं होता!"
say gm8 Kore $L "[Indian village woman, 40; eerily cheerful, sweet, smiling, slow and clear] गोपी को? ज़मीन खा गई।"
say p9 Enceladus $L "[Indian man, 35; ghostly whisper calling a child from far below in the dark, long and drawn out] बिट्टू… ओ बिट्टू…"
say p11 Enceladus $L "[Indian father, 35; urgent secret whisper, very close] श्श्श… माँ को मत बताना।"
say m12 Sulafat $L "[Indian mother; very sweet and soft, slow, with something wrong underneath] किससे बात कर रहा है… बेटा?"
