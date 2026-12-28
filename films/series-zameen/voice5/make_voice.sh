#!/bin/sh
# Ep 28 ज़मीन मत छूना P5. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 20; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
B="10-year-old Indian village boy telling a scary secret, close to the microphone"
say n0 Leda $A "[$B; whispering, then suddenly decided] पीछे माँ… नीचे पापा… और मैंने चुन लिया।"
say n1 Leda $A "[$B; breathless, fast, shouting the last word] मैंने मुन्नी को पीठ पर उठाया… और कूद गया!"
say n2 Leda $A "[$B; holding his breath, then amazed, slow] पैर ज़मीन से लगे… और ज़मीन ने… कुछ नहीं किया।"
say n4 Leda $A "[$B; hushed, tension rising fast, cut off at the end] वो मुझे पकड़ने नीचे झुकी… और जैसे ही उसका हाथ ज़मीन से लगा…"
say n5 Leda $A "[$B; slow, realising a terrible truth] ज़मीन हमें नहीं… उन्हें खाती थी।"
say n6 Leda $L "[$B; soft, moved, almost crying with relief, every word clear] और मेरी असली माँ… नीचे आ गई!"
say n8 Leda $L "[$B; calm, happy, relieved] हम शहर आ गए। पक्का मकान… न रस्सी… न डर।"
say n9 Leda $L "[$B; whispering in dread] फिर एक रात… मेरे गाल पर कुछ टपका।"
say n11 Leda $L "[$B; whispering, cold] और गाँव की उस कोठरी में…"
say n12 Leda $A "[$B; very slow, cold whisper, horrified] मुन्नी ने एक बार भी… ज़मीन नहीं छुई थी।"
say m1 Sulafat $L "[Indian mother; furious terrifying scream, evil, echoing] रुक जा, बिट्टू!"
say p3 Enceladus $L "[Indian father, 35; crying with relief, warm, hugging his son, every word clear] मैं मरा नहीं था, बेटा… हर रात तुम दोनों को लेने आता था।"
say u7 Zephyr $L "[6-year-old Indian girl; sweet, smiling, secretive, slow] पापा… मुझे नीचे मत उतारना।"
say u10 Zephyr $L "[6-year-old Indian girl; hanging in the dark above, sing-song whisper, smiling, creepy] भैया… नींद नहीं आ रही?"
say u11 Zephyr $L "[6-year-old Indian girl; weak, crying, scared, trapped, calling from far away] भैया… मैं यहाँ हूँ… भैया…"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] ऐसी ही नई कहानी के लिए… फ़ॉलो और सब्सक्राइब करो।"
