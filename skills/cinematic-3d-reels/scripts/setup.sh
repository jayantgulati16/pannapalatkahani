#!/bin/sh
# Builds the studio in one folder: sh setup.sh [/path/to/studio]   (default ~/studio3d). About 5 minutes, 1.6 GB. Needs python >=3.11 (bpy says which), node/npm, ffmpeg, and network access to pypi + npm only.
set -e
SK=$(cd "$(dirname "$0")/.." && pwd); D=${1:-$HOME/studio3d}; mkdir -p "$D"; D=$(cd "$D" && pwd); cd "$D"; echo "studio: $D"
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
[ -x v/bin/python ] || { for p in python3.13 python3.12 python3.11 python3; do command -v $p >/dev/null || continue; rm -rf v; $p -m venv v && v/bin/pip -q install bpy numpy scipy opencv-contrib-python-headless pillow OpenEXR && break; done; }
v/bin/python -c "import bpy,cv2,scipy,OpenEXR; print('blender',bpy.app.version_string)"
if [ ! -f lib/ok ]; then mkdir -p lib np; cd np
 for p in ara3d-data@1.4.0 aframe-enviropacks@0.10.0 @threenative/procedural-environment@0.1.31 @dgreenheck/ez-tree@1.1.0; do t=$(npm pack "$p" --silent | tail -1); mkdir -p "${t%.tgz}"; tar xzf "$t" -C "${t%.tgz}"; done; cd ..
 rm -rf lib/ara lib/env lib/scans lib/ez; mv np/ara3d-data-*/package/assets lib/ara; mv np/aframe-enviropacks-*/package/asset lib/env; mv np/threenative-procedural-environment-*/package/scans lib/scans; mkdir -p lib/ez; cp -r np/dgreenheck-ez-tree-*/package/src/lib/assets/* lib/ez/; cp np/dgreenheck-ez-tree-*/package/src/app/public/dirt_*.jpg lib/ez/; rm -rf np; touch lib/ok; fi
mkdir -p out voice vo sounds f f24 t signs fonts; cp "$SK"/scripts/engine/*.py .; cp "$SK"/scripts/tools/*.py .; cp "$SK"/assets/signs/*.png signs/; cp "$SK"/assets/fonts/* fonts/
for f in "$SK"/scripts/project/*; do [ -e "$(basename "$f")" ] || cp "$f" .; done          # never overwrite a film that is being worked on
sed -i "s#/STUDIO#$D#g" *.py
python3 -c "import playwright" 2>/dev/null || echo "note: titles.py and comic.py need python playwright with chromium (pip install playwright && playwright install chromium)"
echo "ready. test:  cd $D && sh run.sh film.py chase,behind,zoom 432 4 0.5,2,3.5 $D/t && v/bin/python sheet.py t chase behind zoom"
