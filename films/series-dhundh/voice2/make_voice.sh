#!/bin/sh
# Milestone 44, Part 2. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 20; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
R="27-year-old Indian man, soft low voice, telling a friend what happened that night, close to the microphone, natural Hindi"
K="70-year-old Indian caretaker from the hills, thin warm raspy old voice, slow, kind like a grandfather, natural Hindi"
say n1 Achird $A "[$R; dead serious, slow, a pause before the second sentence, the last words almost a whisper] उस रात मैंने एक आदमी को ख़ाली कुर्सी से बातें करते देखा। और कुर्सी ने… जवाब दिया।"
say s2 Enceladus $A "[a man's calm, sweet voice, low and very close to the ear, smiling, slow, every word perfectly clear, chilling] आगे देख… घर आ गया।"
say n4 Achird $A "[$R; hushed, uneasy] पिछला दरवाज़ा खुला था। वो मैंने… नहीं खोला था।"
say n7 Achird $A "[$R; breathless, after running] पूरे जंगल में… बस एक खिड़की में रोशनी थी।"
say r9 Achird $A "[27-year-old Indian man, polite, puzzled, quiet] दूसरा कप… किसका है?"
say r9b Achird $L "[27-year-old Indian man, confused, a little nervous] मैं तो… अकेला हूँ।"
say n14 Achird $A "[$R; disbelief, slow] नीचे… मेरी गाड़ी नहीं थी।"
say c14 Achird $A "[27-year-old Indian man, flat, calm, smiling, sweet and wrong, slow, very clear] अभी नहीं।"
say n16 Achird $A "[$R; shaken whisper, a long pause in the middle] कुर्सी पर… मैं बैठा था।"
say k8 Charon $L "[$K; delighted to see a guest] आओ बेटा। चाय तैयार है।"
say k9 Charon $L "[$K; soft, looking past him, smiling, every word slow] जो तुम्हारे साथ आया है।"
say k9b Charon $L "[$K; a small chuckle first, then light and friendly] मज़ाक कर रहा था, बेटा।"
say k11 Charon $L "[$K; suddenly grave, no smile, a real warning, very slow] रात दो बजे के बाद नीचे मत उतरना। और कोई दरवाज़ा खटखटाए… तो मत खोलना। चाहे आवाज़… मेरी ही क्यों न हो।"
say k12 Charon $L "[$K; sweet, through a closed door, calling softly] बेटा… चाय ठंडी हो रही है।"
say k13 Charon $L "[$K; an old man laughing happily, a wheezy long laugh with a friend, no words] हा हा हा… हे हे हे हे।"
say k14 Charon $L "[$K; cheerful gossip, half whisper, smiling] ऊपर वाला मेहमान… सो गया?"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] पार्ट थ्री देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"
