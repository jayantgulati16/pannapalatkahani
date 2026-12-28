#!/bin/sh
# Ep 27 ज़मीन मत छूना P4. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 20; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
B="10-year-old Indian village boy telling a scary secret, close to the microphone"
say n0 Leda $A "[$B; whispering, cold] माँ मिल गई थी… पर ठीक पीछे, एक और माँ खड़ी थी।"
say n3 Leda $A "[$B; breathless, running, fast] मैंने मुन्नी का हाथ पकड़ा… और भागा।"
say n4 Leda $A "[$B; breathless, then horrified at his own mistake] तभी मेरा पैर फिसला… और मैंने रस्सी पकड़ ली।"
say n5 Leda $A "[$B; hushed, slow, terrified] एक… रस्सी… हिली। और पूरे गाँव ने… एक साथ मेरी तरफ़ देखा।"
say n7 Leda $A "[$B; breathless whisper, last words slow and scared] वो पुल पर नहीं… पुल के नीचे से आ रहे थे।"
say n8 Leda $A "[$B; frozen, whispering] सामने… गोपी खड़ा था।"
say n9 Leda $A "[$B; out of breath, then a sudden amazed shout on the last word] आगे पुल ख़त्म… और नीचे… पापा!"
say n12 Leda $A "[$B; whispering, desperate, last sentence slowly, asking the listener directly] पीछे माँ… नीचे पापा… तुम होते… तो कूदते?"
S="Indian mother; very sweet, slow, smiling, with something evil underneath"
say m1 Sulafat $L "[$S; leaning over a child] अब तू सब जान गया, बेटा… तो अब तू भी… यहीं लटकेगा।"
say m10 Sulafat $L "[$S; pretending to be worried, loving, pleading] मत कूद, बेटा… ज़मीन खा जाएगी!"
say a2 Sulafat $L "[Indian mother, desperate, screaming to save her son, hoarse, fast] भाग बिट्टू! भाग! और कोई रस्सी मत छूना!"
say k6 Algenib $L "[very old Indian village man, gravelly; quiet, pleased, slow, sinister] मैंने कहा था ना, बेटा… रस्सी सबको… पकड़ के रखती है।"
say g8 Puck $L "[11-year-old Indian boy with a high child voice; cheerful but empty and flat, like a puppet] देख बिट्टू… कुछ नहीं होता!"
say p9 Enceladus $L "[Indian father, 35; urgent shout from far below, loving, desperate, every word clear] कूद जा, बेटा! नीचे कूद जा!"
say u11 Zephyr $L "[6-year-old Indian girl; secret whisper into her brother's ear, too calm for a child, slow] भैया… पापा तो मर गए थे ना? फिर नीचे… कौन है?"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] आख़िरी भाग देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"
