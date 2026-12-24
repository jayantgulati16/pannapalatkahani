#!/bin/sh
# Ep 23 खरमास की बारात. Key in /root/.gemini_key (never committed). sh make_voice.sh [ids]
T=/home/claude/tools/gemini_tts.py; cd "$(dirname "$0")"; ARGS="$*"
say(){ id=$1; v=$2; m=$3; shift 3
 [ -n "$ARGS" ] && { case " $ARGS " in *" $id "*) ;; *) return;; esac; }
 [ -z "$ARGS" ] && [ -f $id.wav ] && return
 python3 $T $id.wav $v $m "$1" || { sleep 25; python3 $T $id.wav $v $m "$1"; }; sleep 6; }
A=gemini-3.8-flash-tts; L=gemini-3.8-flash-lite-tts
N="Hindi horror storyteller, low, close to the microphone"
say n1 Sulafat $A "[$N; a chilling warning, tense, steady pace, the last words slower and colder] अगर बंद मैरिज गार्डन में रात दो बजे बैंड बजने लगे… तो गेट मत खोलना।"
say n2 Sulafat $A "[$N; setting the scene, quiet, brisk pace] खरमास चल रहा था। चौदह जनवरी तक एक भी शादी नहीं। गार्डन में बस एक चौकीदार था… रमेश।"
say n3 Sulafat $A "[$N; suspense rising, brisk pace] एक-एक करके सारी लाइटें जल उठीं… और गेट अपने आप खुल गया।"
say n4 Sulafat $A "[$N; hushed and eerie, brisk pace, last words almost a whisper] कोहरे से एक बारात निकली। बैंड बज रहा था… पर किसी का चेहरा नहीं था।"
say n5 Sulafat $A "[$N; whispering in dread] रमेश ने नीचे देखा… सबके पैर उल्टे थे।"
say n6 Sulafat $A "[$N; slow dread, then horrified on the last words] दूल्हे ने सेहरा हटाया… वो चेहरा रमेश का था।"
say n7 Sulafat $A "[$N; very quiet, stunned] पलक झपकी… और सब ग़ायब।"
say n8 Sulafat $A "[$N; matter of fact, brisk pace] सुबह मालिक ने CCTV दिखाया।"
say n9 Sulafat $A "[$N; uneasy, brisk pace] रमेश के हाथों में मेहँदी लगी थी… और जेब में एक कार्ड था।"
say n10 Sulafat $A "[$N; final chilling line, slow] पंद्रह जनवरी। रात दो बजे… बैंड फिर बजा।"
say r1 Achird $L "[nervous thin village watchman, 35; muttering to himself, confused and scared, quick] इस महीने में… बैंड कौन बजा रहा है?"
say r2 Achird $L "[nervous thin village watchman, 35; terrified, stammering, trembling voice, quick] ह… हाँ साहब। निकल गया।"
say r3 Achird $L "[nervous thin village watchman, 35; reading a card, disbelief turning to fear, quick] दूल्हा… रमेश? पंद्रह जनवरी?"
say d1 Charon $L "[dead bridegroom, deep hollow ghostly voice; slow, polite and menacing] चौकीदार… मुहूर्त निकल गया क्या?"
say m1 Orus $L "[gruff middle-aged garden owner; puzzled, a bit angry, quick] रमेश… रात दो बजे तू अकेला किसके साथ नाच रहा था?"
say b1 Leda $L "[ghost bride, soft sweet whisper turning sinister; very close, slow] मुहूर्त निकला नहीं जी… अब आया है।"
