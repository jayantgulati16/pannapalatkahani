# film.js = head + face + engine (3D world→flat) + cast + draw helpers (inserted at `DRAW`) + main (timeline/poses/frame)
cd "$(dirname "$0")"
python3 - <<'PY'
m = open(__import__('os').environ.get('MAIN','p_main.js')).read().replace('`DRAW`', open('p_draw.js').read())
open('film.js', 'w').write(open('head.js').read() + open('face.part.js').read() + open('p_engine.js').read() + open('p_cast.js').read() + m)
PY
