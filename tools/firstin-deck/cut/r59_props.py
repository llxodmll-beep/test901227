"""위험 요소 미니어처 두 개(LP가스 용기 · 전봇대 변압기)를 입체로 그린다: python(bpy) r59_props.py <폴더>"""
import bpy, math, sys, os
from mathutils import Vector
OUT = sys.argv[-1]


def mat(n, c, r=.5, m=0.0, e=0):
    k = bpy.data.materials.new(n); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m
    if e: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = e
    return k


def add(o, m, bev=0, sm=True):
    o.data.materials.append(m)
    if bev: x = o.modifiers.new('b', 'BEVEL'); x.width = bev; x.segments = 4
    if sm:
        for p in o.data.polygons: p.use_smooth = True
    return o


def cyl(r, h, p, m, bev=0, rot=(0, 0, 0)): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=p, rotation=rot, vertices=64); return add(bpy.context.object, m, bev, True)


def box(d, p, m, bev=.02, rot=(0, 0, 0)): bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot); o = bpy.context.object; o.scale = d; bpy.ops.object.transform_apply(scale=True, location=False, rotation=False); return add(o, m, bev, False)


def tube(ps, r, m):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; s = c.splines.new('BEZIER'); s.bezier_points.add(len(ps) - 1)
    for b, p in zip(s.bezier_points, ps): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); c.materials.append(m)


def scene(kind):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    gray, dark, red, yel, steel, conc = mat('g', (.42, .45, .5), .38, .15), mat('d', (.05, .06, .08), .5), mat('r', (.75, .06, .03), .4), mat('y', (.95, .55, .03), .45), mat('s', (.55, .58, .62), .3, .8), mat('c', (.46, .45, .47), .8)
    if kind == 'gas':
        for x, y in ((-.62, 0), (.62, .25)):
            cyl(.52, 1.9, (x, y, 1.05), gray, .24); cyl(.44, .12, (x, y, .06), dark, .02); cyl(.53, .16, (x, y, 1.25), red)
            for a in range(3): t = a * 2.09 + .4; cyl(.03, .4, (x + .26 * math.cos(t), y + .26 * math.sin(t), 2.12), gray)
            bpy.ops.mesh.primitive_torus_add(location=(x, y, 2.32), major_radius=.28, minor_radius=.045); add(bpy.context.object, gray)
            cyl(.07, .3, (x, y, 2.1), steel); cyl(.13, .07, (x, y, 2.27), yel, .02)
        tube([(-.62, -.05, 2.1), (-.2, -.35, 2.5), (.3, -.2, 2.5), (.62, .2, 2.1)], .035, yel); tgt, sz = (0, .1, 1.25), 3.25
    else:
        cyl(.17, 5, (0, 0, 2.5), conc)
        for z in (4.35, 3.75):
            box((2.5, .13, .13), (0, -.18, z), steel, .02)
            for x in (-1.05, -.4, .4, 1.05): cyl(.075, .24, (x, -.18, z + .19), red, .03); tube([(x, 6, z + .45), (x, -.18, z + .32), (x, -6, z + .45)], .022, dark)
        for x in (-.55, .55): cyl(.36, 1.0, (x, -.32, 2.75), gray, .07); cyl(.38, .07, (x, -.32, 3.2), dark, .02); cyl(.055, .24, (x - .13, -.32, 3.36), red); cyl(.055, .24, (x + .13, -.32, 3.36), red); tube([(x - .13, -.32, 3.45), (x - .2, -.25, 3.6), (x, -.18, 3.75)], .02, dark)
        box((1.9, .5, .08), (0, -.25, 2.2), steel, .02); box((.56, .05, .56), (0, -.7, 2.75), yel, .02, (0, math.radians(45), 0)); tgt, sz = (0, 0, 3.35), 3.0
        k = bpy.data.curves.new('b', 'CURVE'); k.dimensions = '2D'; k.fill_mode = 'BOTH'; k.extrude = .02; s = k.splines.new('POLY'); P = [(.05, .26), (-.14, -.03), (-.02, -.03), (-.06, -.27), (.14, .05), (.02, .05)]; s.points.add(5); s.use_cyclic_u = True
        for q, p in zip(s.points, P): q.co = (*p, 0, 1)
        o = bpy.data.objects.new('b', k); bpy.context.collection.objects.link(o); o.location = (0, -.74, 2.75); o.rotation_euler = (math.radians(90), 0, 0); k.materials.append(dark)
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .4, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    def light(p, e, c, s): l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.color = c; l.size = s; o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(tgt) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    light((-4, -5, 7), 750, (1, .9, .78), 2.5); light((5, 2, 5), 500, (.6, .7, 1), 2)
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = sz; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); d = Vector((-.55, -1, .62)); co.location = Vector(tgt) + d * 12; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); sc.camera = co
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 72; sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 520; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = os.path.join(OUT, kind + '.png'); bpy.ops.render.render(write_still=True)


for k in ('gas', 'elec'): scene(k)
