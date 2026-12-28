from world import *
s=setup(700,700,16,amb=(.25,.27,.3)); h=saaya2({}); c=h.root.matrix_world@h.B['head'].head; area((-.8,c.y-.9,c.z+.5),(0,c.y,c.z+.1),(1,.9,.8),14,.4); area((.9,c.y+.3,c.z+.6),(0,c.y,c.z+.1),(.5,.7,1),14,.4)
camera((.12,c.y-.95,c.z+.10),(0,c.y,c.z+.10),62); s.render.filepath='/home/claude/h3d/a.png'; bpy.ops.render.render(write_still=True)
