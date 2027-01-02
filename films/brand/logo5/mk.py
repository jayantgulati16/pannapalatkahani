import uharfbuzz as hb,io,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
from shapely import affinity as AF
F='/home/claude/logo5/fonts/'
class Flat(BasePen):
    def __init__(s,gs): super().__init__(gs); s.c=[]; s.p=None
    def _moveTo(s,p): s.c.append([p])
    def _lineTo(s,p): s.c[-1].append(p)
    def _curveToOne(s,a,b,c):
        p=s.c[-1][-1]
        for i in range(1,25): t=i/24; s.c[-1].append(tuple((1-t)**3*p[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in(0,1)))
    def _closePath(s): pass
def text(t,font):   # one clean shape, y down, font units
    tt=TTFont(F+font+'.woff2'); b=io.BytesIO(); tt.flavor=None; tt.save(b); ft=hb.Font(hb.Face(b.getvalue())); u=hb.Buffer(); u.add_str(t); u.guess_segment_properties(); hb.shape(ft,u); gs=tt.getGlyphSet(); G=[]; x=0
    for i,p in zip(u.glyph_infos,u.glyph_positions):
        pen=Flat(gs); gs[tt.getGlyphName(i.codepoint)].draw(pen); cs=[Polygon(c).buffer(0) for c in pen.c if len(c)>2]; cs.sort(key=lambda q:-q.area); sh=None
        for c in cs: sh=c if sh is None else (sh.difference(c) if sh.contains(c.representative_point()) else sh.union(c))
        if sh is not None: G.append(AF.translate(sh,x+p.x_offset,p.y_offset))
        x+=p.x_advance
    s=unary_union([g.buffer(1.2,join_style=2) for g in G]).buffer(-1.2,join_style=2); return AF.scale(s,1,-1,origin=(0,0))
def d(g,n=1):
    gs=g.geoms if hasattr(g,'geoms') else [g]; r=lambda c:'M'+'L'.join(f'{x:.{n}f} {y:.{n}f}' for x,y in c.coords[:-1])+'Z'
    return ''.join(r(q.exterior)+''.join(r(i) for i in q.interiors) for q in gs)
