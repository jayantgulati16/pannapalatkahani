#!/bin/sh
# Ep 25 ज़मीन मत छूना P2. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 25; python3 $T $id.wav $v $m "$1"; }; sleep 6; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
B="10-year-old Indian village boy telling a scary secret, close to the microphone"
say n0 Leda $A "[$B; tense, brisk pace] पिछली रात… मेरे मरे हुए पापा लौट आए थे।"
say b2 Leda $A "[10-year-old Indian boy; lying to his mother, scared, stammering, quick] ग… गुलेल गिर गई थी, माँ।"
say n2 Leda $A "[$B; whispering with a shiver] उसका हाथ… बर्फ़ जैसा ठंडा था।"
say n3 Leda $A "[$B; hushed, curious, then slow and cold on the last words] माँ गई, तो खाट पर पापा की पर्ची पड़ी थी। रात को… माँ को देखना।"
say b4 Leda $A "[10-year-old Indian boy; innocent question at dinner, normal voice] माँ, तुम कभी खाती क्यों नहीं?"
say n6 Leda $A "[$B; whispering, brisk pace] उस रात मैंने सोने का नाटक किया। एक आँख… खुली रखकर।"
say n7 Leda $A "[$B; whispering in dread] माँ की खाट ख़ाली थी… और अब भी हिल रही थी।"
say n8 Leda $A "[$B; whispering, frightened, long pause between the two sentences] तभी मेरे गाल पर कुछ टपका। ... चिपचिपे धागे… और सब ऊपर जा रहे थे।"
say n10 Leda $A "[$B; barely breathing, long pause between the two sentences] मैंने ऊपर देखा… ... पर उसकी परछाई…"
say n12 Leda $A "[$B; quiet, confused, brisk pace] सुबह, माँ बिल्कुल पहले जैसी थी।"
S="Indian mother; very sweet and soft, slow, with something wrong underneath"
say m1 Sulafat $L "[$S; smiling, face very close] नीचे… क्या देख रहा था, बेटा?"
say m2 Sulafat $L "[$S; pleased, almost purring] अच्छा बच्चा।"
say m4 Sulafat $L "[$S; tiny pause, evasive, smiling] मैं… बाद में खाती हूँ।"
say u5 Zephyr $L "[6-year-old Indian girl; secret whisper into her brother's ear, serious, too calm for a child] भैया… ये सवाल दोबारा मत पूछना।"
say m11 Sulafat $L "[$S; hanging above in the dark, slow hissing whisper, delighted] सोया नहीं… बेटा?"
say m12 Sulafat $L "[$S; bright cheerful morning voice] रात को बुरा सपना देखा?"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] भाग तीन देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"
