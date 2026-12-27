from human import *
def mat(n,col,rough=.5,metal=0,coat=0,bump=None,emit=0,sss=0,alpha=None):
    m,N,L,p=newmat(n); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; p.inputs['Coat Weight'].default_value=coat; p.inputs['Subsurface Weight'].default_value=sss
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    if bump: t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bump[0]; t.inputs['Detail'].default_value=6; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=bump[2]; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],t.inputs[0]); L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    return m
def meshob(n,v,f,m,par=None,smooth=True,bevel=0,seg=3,sub=0,mw=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v],[],f); me.polygons.foreach_set('use_smooth',[smooth]*len(f)); me.materials.append(m); me.update(); o=link(bpy.data.objects.new(n,me),par)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    if bevel and smooth: w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def box(c,s,m,par=None,bevel=.004,rot=None,seg=3):
    x,y,z=[q/2 for q in s]; o=meshob('box',[(a*x,b*y,d*z) for d in(-1,1) for b in(-1,1) for a in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)],m,par,bevel=bevel,seg=seg); o.location=c
    if rot: o.rotation_euler=rot
    return o
def lathe(prof,m,par=None,c=(0,0,0),rot=None,n=48,smooth=True,sc=(1,1),bevel=0):   # profile [(z,r)]
    v=[(r*math.cos(2*math.pi*i/n)*sc[0],r*math.sin(2*math.pi*i/n)*sc[1],z) for z,r in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,j*n+n+(i+1)%n,j*n+n+i) for j in range(len(prof)-1) for i in range(n)]; k=len(prof)-1
    if prof[0][1]>1e-5: f.append(tuple(range(n-1,-1,-1)))
    if prof[-1][1]>1e-5: f.append(tuple(k*n+i for i in range(n)))
    o=meshob('lathe',v,f,m,par,smooth=smooth,bevel=bevel); o.location=c
    if smooth: o.data.set_sharp_from_angle(angle=math.radians(38))
    if rot: o.rotation_euler=rot
    return o
def tube(P,r,m,par=None,cyc=False,rad=None,res=6,ru=8,poly=False):
    cu=bpy.data.curves.new('tube','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.resolution_u=ru; cu.use_fill_caps=True; cu.materials.append(m)
    if poly:
        sp=cu.splines.new('POLY'); sp.points.add(len(P)-1); [setattr(b,'co',(*p,1)) for b,p in zip(sp.points,P)]
    else:
        sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(P)-1)
        for i,(b,p) in enumerate(zip(sp.bezier_points,P)): b.handle_left_type=b.handle_right_type='AUTO'; b.co=p; b.radius=rad[i] if rad else 1
    sp.use_cyclic_u=cyc; return link(bpy.data.objects.new('tube',cu),par)
def empty(par=None,loc=(0,0,0),rot=None): o=link(bpy.data.objects.new('e',None),par); o.location=loc; o.rotation_euler=rot or (0,0,0); return o
def text(s,size,m,par=None,loc=(0,0,0),rot=(math.pi/2,0,0),ext=.001,font=None,align='CENTER',bold=False):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=align; c.align_y='CENTER'; c.materials.append(m)
    if font: c.font=bpy.data.fonts.load(font,check_existing=True)
    o=link(bpy.data.objects.new('t',c),par); o.location=loc; o.rotation_euler=rot; return o
def dslr(par=None,loc=(0,0,0),rot=None,screen=None):   # our own camera, no maker's name
    e=empty(par,loc,rot); bk=mat('camb',(.012,.012,.013),.55,bump=(700,.35,.0006)); gl=mat('camg',(.02,.02,.022),.25); rb=mat('camr',(.018,.018,.018),.85,bump=(900,.6,.001)); rd=mat('camred',(.45,.02,.02),.35); ls=mat('lens',(.01,.012,.03),.03,coat=1)
    box((0,0,0),(.128,.052,.082),bk,e,.010,seg=5); box((-.050,-.014,-.002),(.034,.050,.086),rb,e,.012,seg=5); sv=mat('cams',(.52,.50,.46),.30,metal=1,bump=(300,.15,.0004)); box((0,0,.0355),(.1285,.0525,.0135),sv,e,.005,seg=4); box((.004,.002,.052),(.050,.048,.028),sv,e,.009,seg=4); box((.004,.030,.052),(.026,.010,.018),rb,e,.003); box((.012,.0275,-.004),(.066,.004,.050),gl if screen is None else screen,e,.0015)
    lathe([(0,.036),(.012,.036),(.013,.034),(.050,.034),(.051,.036),(.075,.036),(.076,.034),(.090,.034),(.091,.031),(.084,.028)],rb,e,(.010,-.022,.0),(math.pi/2,0,0)); lathe([(0,.0285),(.004,.020),(.006,.0)],ls,e,(.010,-.101,.0),(math.pi/2,0,0)); lathe([(0,.0355),(.0016,.0355)],rd,e,(.010,-.090,0),(math.pi/2,0,0))
    lathe([(0,.011),(.009,.011),(.010,.009)],sv,e,(-.048,-.002,.041)); lathe([(0,.009),(.007,.009)],sv,e,(.046,.0,.041)); lathe([(0,.0065),(.006,.006)],rd,e,(-.050,-.026,.043),(.4,0,0)); return e
def lantern(par=None,loc=(0,0,0),rot=None,e=18,on=True):   # kerosene lantern
    r=empty(par,loc,rot); ir=mat('lant',(.10,.045,.022),.45,metal=.75,bump=(60,.5,.002)); g=mat('lglass',(1,1,1),.02); p=[q for q in g.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; p.inputs['Transmission Weight'].default_value=1; p.inputs['IOR'].default_value=1.15
    lathe([(-.36,.066),(-.355,.070),(-.30,.070),(-.285,.045),(-.27,.040)],ir,r); lathe([(-.115,.034),(-.105,.050),(-.095,.050),(-.075,.028),(-.055,.030),(-.050,.018)],ir,r); b=lathe([(-.27,.034),(-.235,.052),(-.19,.054),(-.14,.040),(-.115,.032)],g,r); b.visible_shadow=False
    for sx in(-1,1): tube([(sx*.068,0,-.33),(sx*.080,0,-.22),(sx*.060,0,-.10),(sx*.030,0,-.065)],.005,ir,r)
    tube([(-.072,0,-.16),(-.075,0,-.05),(0,0,.0),(.075,0,-.05),(.072,0,-.16)],.0028,ir,r)
    for a in range(3): tube([(.056*math.cos(q),.056*math.sin(q),-.235+.045*a) for q in [i*math.pi/8 for i in range(16)]],.0016,ir,r,cyc=True)
    if on: f=lathe([(0,.002),(.010,.0085),(.022,.007),(.045,.0004)],mat('flame',(1,.42,.10),emit=28),r,(0,0,-.262)); f.visible_shadow=False; d=bpy.data.lights.new('fl','POINT'); d.color=(1,.50,.20); d.energy=e; d.shadow_soft_size=.02; r['lamp']=d.name; o=link(bpy.data.objects.new('fl',d),r); o.location=(0,0,-.235)
    return r
