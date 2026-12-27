#!/bin/sh
# Ep 26 ज़मीन मत छूना P3. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 15; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
B="10-year-old Indian village boy telling a scary secret, close to the microphone"
say n0 Leda $A "[$B; whispering, cold] मेरी माँ… इंसान नहीं थी।"
say n1 Leda $A "[$B; hushed, tense, brisk pace] घर में एक कोठरी थी, जहाँ जाना मना था। आज… अंदर से कोई खटखटा रहा था।"
say n2 Leda $A "[$B; whispering, last words slow] चाबी माँ के गले में थी। और माँ दिन में सोती थी… खुली आँखों से।"
say n3 Leda $A "[$B; whispering, holding his breath, then shocked] मैंने हाथ बढ़ाया… और उसकी पुतलियाँ मेरी तरफ़ घूम गईं।"
say n4 Leda $A "[$B; whispering in the dark, slow] कोठरी में दो गठरियाँ लटक रही थीं। एक बड़ी… और एक छोटी।"
say n5 Leda $A "[$B; frightened, long pause between the two sentences] तभी… बड़ी वाली हिली! ... अंदर… माँ थी।"
say b9 Leda $A "[10-year-old Indian boy; scared, asking his mother, quick] और… गाँव वाले?"
S="Indian mother, tied up for three years; weak, hoarse, crying, loving"
say a6 Sulafat $L "[$S; seeing her son again, crying, the name clear] बिट्टू! बिट्टू… मेरा बच्चा!"
say a7 Sulafat $L "[$S; urgent frightened warning] बेटा… बाहर जो है, वो मैं नहीं हूँ!"
say a8 Sulafat $L "[$S; remembering in horror, whispering] तीन साल पहले वो रस्सी से उतरी… और मेरा चेहरा पहन लिया।"
say a9 Sulafat $L "[$S; hopeless whisper] इस गाँव में… अब कोई इंसान नहीं है।"
say a10 Sulafat $L "[$S; suddenly panicking, stops in the middle of the sentence] बिट्टू… उस छोटी गठरी में तो…"
say u11 Zephyr $L "[6-year-old Indian girl; singsong, sweet, too calm, every word clear] भैया… देखो, माँ जाग गई है।"
say m12 Sulafat $L "[Indian mother; very sweet, slow, smiling, with something evil underneath] मिल गई… तुझे तेरी माँ?"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] भाग चार देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"
