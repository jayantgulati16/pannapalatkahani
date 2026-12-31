#!/bin/sh
# Milestone 44, Part 3. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/studio/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 40; python3 $T $id.wav $v $m "$1"; }; sleep 20; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
R="27-year-old Indian man, soft low voice, telling a friend what happened that night, close to the microphone, natural Hindi"
K="70-year-old Indian caretaker from the hills, thin warm raspy old voice, slow, kind like a grandfather, natural Hindi"
Z="24-year-old Indian man reading aloud from his own diary at night, gentle tired voice, afraid, close to the microphone, natural Hindi"
say n1 Achird $A "[$R; dead serious, quiet, slow, a pause after the first sentence] फ़ोन में नेटवर्क नहीं था। फिर भी… मैसेज आया।"
say n1b Achird $A "[$R; shaken whisper, slow] मेरे… अपने नंबर से।"
say n2 Achird $A "[$R; hushed, a long pause in the middle, dread] जो बैठा था… वो उठ चुका था।"
say n3 Achird $A "[$R; low, tense, quick] दरवाज़े पर काका थे। मुझे… दूसरा रास्ता चाहिए था।"
say n4 Achird $A "[$R; barely breathing, disbelief, a pause in the middle] वो लिखावट… मेरी थी।"
say s1 Puck $A "[$Z; warm at first, remembering] हम पाँच दोस्त थे। बारिश में… यहीं फँस गए।"
say s2 Puck $L "[$Z; hopeful, calm] काका कहते हैं… सुबह मैकेनिक आएगा।"
say s3 Puck $L "[$Z; the hope is gone, slow, hollow] पर यहाँ सुबह… आती ही नहीं।"
say s4 Puck $A "[$Z; whispering, terrified, a long pause in the middle] फ़ोटो में… मैं दो बार हूँ।"
say cta Sulafat $L "[Hindi horror storyteller, soft creepy whisper, inviting] पार्ट फ़ोर देखने के लिए… फ़ॉलो और सब्सक्राइब करो।"
