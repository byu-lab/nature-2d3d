# scene.py — "Lembah Hijau" — nature 2D-in-3D, realistis kartun, detail & kompleks
# Dibuat BARU dari nol, tanpa skill lama, tanpa reuse kode/desain lama.
# Blender 4.5, Cycles CPU. Build scene -> scene.blend (tidak render di sini).
# Render preview: blender -b --python render_frames.py  (buka scene.blend dulu)
import bpy, math, random
from mathutils import Vector

random.seed(7)
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = BASE_DIR
BLEND = os.path.join(OUT, "scene.blend")

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

S = bpy.context.scene
S.frame_start = 1
S.frame_end = 300
S.render.fps = 30
S.render.engine = 'CYCLES'
S.cycles.samples = 32
S.cycles.use_denoising = True
S.render.resolution_x = 1080
S.render.resolution_y = 1920
S.render.resolution_percentage = 100
S.view_settings.exposure = 0.75
S.view_settings.look = 'AgX - Medium High Contrast'

# ---------- materials ----------
def mat(name, rgb, rough=0.6, metal=0.0, trans=0.0, emit=0.0, emit_rgb=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1.0)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans > 0:
        k = "Transmission Weight" if "Transmission Weight" in b.inputs else "Transmission"
        b.inputs[k].default_value = trans
    if emit > 0 and emit_rgb:
        b.inputs["Emission Color"].default_value = (*emit_rgb, 1.0)
        b.inputs["Emission Strength"].default_value = emit
    return m

GRASS   = mat("Grass", (0.07, 0.38, 0.12), 0.85)
GRASS2  = mat("GrassLight", (0.12, 0.48, 0.15), 0.85)
LEAF    = mat("Leaf", (0.04, 0.32, 0.09), 0.7)
LEAF2   = mat("Leaf2", (0.08, 0.42, 0.12), 0.7)
TRUNK   = mat("Trunk", (0.32, 0.20, 0.11), 0.9)
TRUNK2  = mat("Trunk2", (0.42, 0.28, 0.16), 0.9)
ROCK    = mat("Rock", (0.28, 0.28, 0.30), 0.95)
ROCK2   = mat("Rock2", (0.38, 0.36, 0.33), 0.95)
RIVER   = mat("River", (0.05, 0.32, 0.58), 0.12)
FALL    = mat("FallWater", (0.55, 0.78, 0.92), 0.15, trans=0.4)
FALL_D  = mat("FallDark", (0.32, 0.58, 0.85), 0.15, trans=0.3)
FOAM    = mat("Foam", (0.95, 0.98, 1.0), 0.4)
MTN     = mat("Mountain", (0.18, 0.33, 0.28), 0.9)
MTN2    = mat("Mountain2", (0.22, 0.38, 0.44), 0.9)
SNOW    = mat("Snow", (0.95, 0.97, 1.0), 0.5)
CLOUD   = mat("Cloud", (1.0, 1.0, 1.0), 0.9)
WOOD    = mat("Wood", (0.55, 0.35, 0.18), 0.8)
WOOD2   = mat("WoodDark", (0.38, 0.24, 0.12), 0.8)
FLOWER_R = mat("FlowerRed", (0.92, 0.20, 0.25), 0.5)
FLOWER_Y = mat("FlowerYellow", (0.98, 0.78, 0.15), 0.5)
FLOWER_W = mat("FlowerWhite", (0.98, 0.98, 0.95), 0.5)
FLOWER_P = mat("FlowerPink", (0.95, 0.55, 0.70), 0.5)
STEM    = mat("Stem", (0.15, 0.45, 0.15), 0.8)
MUSH_R  = mat("Mushroom", (0.90, 0.25, 0.20), 0.5)
BIRD_M  = mat("Bird", (0.12, 0.12, 0.16), 0.6)
BUTTER  = mat("Butterfly", (0.95, 0.55, 0.10), 0.4, emit=0.4, emit_rgb=(0.95,0.55,0.10))
SUN_M   = mat("SunDisc", (1.0, 0.90, 0.55), 0.3, emit=2.0, emit_rgb=(1.0,0.90,0.55))

def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def sphere(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    o = bpy.context.object; o.name = name
    o.scale = scale; o.data.materials.append(material)
    return o

def cone(name, loc, r, depth, material):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, depth=depth, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(material)
    return o

def cube(name, loc, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale; o.data.materials.append(material)
    return o

def cyl(name, loc, r, depth, material, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.data.materials.append(material)
    return o

def key(obj, frame, loc=None, rot=None):
    if loc is not None: obj.location = loc
    if rot is not None: obj.rotation_euler = rot
    obj.keyframe_insert(data_path="location", frame=frame)
    obj.keyframe_insert(data_path="rotation_euler", frame=frame)

# ---------- world / langit ----------
world = bpy.data.worlds["World"]
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.78, 0.96, 1.0)
bg.inputs["Strength"].default_value = 0.4

sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
bpy.context.collection.objects.link(sun)
sun.data.energy = 1.8
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
# matahari bulat di langit
sphere("SunDisc", (-6.5, 12, 11.5), (1.1, 1.1, 1.1), SUN_M)

# ---------- tanah lembah ----------
bpy.ops.mesh.primitive_plane_add(size=70, location=(0, 2, 0))
ground = bpy.context.object; ground.name = "Ground"
ground.data.materials.append(GRASS)
# jalur tanah di tepi sungai
for i, (x, y, s) in enumerate([(-1.6,-3,1.4), (1.9,1.5,1.6), (-1.4,4.5,1.3), (1.7,-5.5,1.2)]):
    sphere(f"Bank{i}", (x, y, 0.05), (s, s*0.7, 0.12), mat(f"BankMat{i}", (0.55,0.45,0.28), 0.95))

# bukit hijau latar (bola pipih) - lebih jauh & lebih rendah agar tidak menutup tebing
for i, (x, y, sx, sy, sz) in enumerate([(-9, 12, 7, 4, 1.8), (9, 13, 8, 4, 2.0), (-4, 15, 8, 4, 2.2), (5, 16, 9, 4, 2.4)]):
    sphere(f"Hill{i}", (x, y, 0.2), (sx, sy, sz), GRASS2 if i % 2 else LEAF)

# gunung + salju (salju kecil saja di puncak)
for i, (x, y, r, h) in enumerate([(-8, 19, 5.5, 9), (0, 21, 6.5, 11), (8, 19, 5.0, 8.5)]):
    c = cone(f"Mountain{i}", (x, y, h/2 - 0.5), r, h, MTN if i != 1 else MTN2)
    cone(f"Snow{i}", (x, y, h - 0.7), r*0.18, h*0.18, SNOW)

# ---------- sungai berliku ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.06))
river = bpy.context.object; river.name = "River"
river.scale = (1.15, 16, 1)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.subdivide(number_cuts=24)
bpy.ops.object.mode_set(mode='OBJECT')
for v in river.data.vertices:
    # v.co.y sekarang sudah dalam satuan dunia (-16..16), jadi lengkung terlihat
    v.co.x += math.sin(v.co.y * 0.18) * 0.9
    v.co.z += math.sin(v.co.y * 0.5) * 0.02
river.data.materials.append(RIVER)

# tebing air terjun di ujung sungai (y ~ 9, di depan bukit)
cube("Cliff", (0.5, 9.5, 1.2), (1.8, 0.8, 1.2), ROCK)
cube("Cliff2", (-1.8, 9.8, 0.9), (1.2, 0.7, 0.9), ROCK2)
cube("CliffTop", (0.5, 9.5, 2.35), (2.0, 0.9, 0.25), GRASS2)
# tirai air terjun: dua lapis (lapis depan lebih sempit + lebih gelap) agar
# tidak terlihat seperti satu papan putih datar
fall = cube("Waterfall", (0.5, 8.7, 1.2), (1.4, 0.15, 1.2), FALL)
fall2 = cube("Waterfall2", (0.5, 8.55, 1.15), (1.0, 0.10, 1.05), FALL_D)
for i, dx in enumerate([-0.9, -0.45, 0.0, 0.45, 0.9]):
    cube(f"FallStreak{i}", (0.5+dx, 8.45, 1.25), (0.14, 0.06, 1.15), FOAM if i % 2 else FALL_D)
# busa di bawah air terjun
sphere("FoamFall", (0.5, 7.8, 0.25), (1.3, 0.8, 0.25), FOAM)
# aliran putih di sungai (garis busa)
for i, y in enumerate([-6, -2, 2, 6]):
    sphere(f"Foam{i}", (math.sin(y*0.18)*0.9, y, 0.10), (0.22, 0.55, 0.05), FOAM)

# ---------- pohon pinus (sway via empty) ----------
swayers = []
def pine(x, y, s):
    # PENTING: anak empty harus di koordinat LOKAL (0,0,...), bukan (x,y,...)
    # kalau tidak, posisi dunia jadi dobel dan pohon terlempar keluar frame.
    e = bpy.data.objects.new(f"PineEmpty_{x}_{y}", None)
    bpy.context.collection.objects.link(e); e.location = (x, y, 0); e.empty_display_size = 0.2
    trunk = cyl("PineTrunk", (0, 0, 0.7*s), 0.16*s, 1.4*s, TRUNK)
    layers = []
    for j, (dy, r, h) in enumerate([(1.3, 1.05, 1.6), (2.1, 0.82, 1.4), (2.8, 0.58, 1.2)]):
        layers.append(cone(f"PineLayer{j}", (0, 0, dy*s), r*s, h*s, LEAF if j % 2 == 0 else LEAF2))
    for o in [trunk] + layers:
        o.parent = e
    swayers.append(e)
    return e

def broadleaf(x, y, s):
    e = bpy.data.objects.new(f"TreeEmpty_{x}_{y}", None)
    bpy.context.collection.objects.link(e); e.location = (x, y, 0); e.empty_display_size = 0.2
    trunk = cyl("TreeTrunk", (0, 0, 0.9*s), 0.20*s, 1.8*s, TRUNK2)
    blobs = []
    for j, (dx, dy, dz, r) in enumerate([(0,0,2.3,1.15),(0.8,0.3,1.9,0.8),(-0.7,0.2,2.0,0.85),(0,0.5,2.9,0.8)]):
        blobs.append(sphere(f"Canopy{j}", (dx*s, dy*s, dz*s), (r*s, r*s, r*s*0.85), LEAF2 if j % 2 else LEAF))
    for o in [trunk] + blobs:
        o.parent = e
    swayers.append(e)
    return e

for (x, y, s) in [(-5.2,-2,1.15), (-4.6,2.5,1.35), (-5.5,6,1.0), (5.0,-3,1.2), (4.8,3,1.4), (5.6,6.5,1.05), (-3.2,8,0.9), (3.4,8.5,0.95)]:
    pine(x, y, s)
for (x, y, s) in [(-4.2,-5,1.0), (4.4,-5.5,1.1), (-6.2,4,0.9), (6.0,1,0.9)]:
    broadleaf(x, y, s)

# semak + rumput
for i in range(26):
    x = random.uniform(-6.5, 6.5); y = random.uniform(-6, 9)
    if abs(x - math.sin(y*0.18)*0.9) < 1.6: continue
    sphere(f"Bush{i}", (x, y, 0.25), (random.uniform(0.35,0.7), random.uniform(0.35,0.6), 0.28), LEAF2 if i % 2 else GRASS2)
for i in range(40):
    x = random.uniform(-6, 6); y = random.uniform(-6, 8)
    if abs(x - math.sin(y*0.18)*0.9) < 1.5: continue
    cone(f"GrassTuft{i}", (x, y, 0.22), 0.09, 0.45, GRASS2)

# batu
for i, (x, y, s) in enumerate([(-2.8,-4.2,0.55), (2.9,-1.5,0.7), (-3.4,3.8,0.45), (3.1,5.2,0.6), (-1.9,7.5,0.5), (2.2,7.8,0.4), (0.2,-6.2,0.65)]):
    o = sphere(f"Rock{i}", (x, y, 0.18), (s, s*0.8, s*0.55), ROCK if i % 2 else ROCK2)
    o.rotation_euler = (0, 0, random.uniform(0, 3))

# ---------- jembatan kayu melengkung ----------
bridge_y = -1.0
for i in range(9):
    t = i / 8.0
    x = -2.2 + t * 4.4
    z = 0.55 + math.sin(t * math.pi) * 0.55
    p = cube(f"Plank{i}", (x, bridge_y, z), (0.28, 0.55, 0.06), WOOD if i % 2 else WOOD2)
    p.rotation_euler = (0, math.radians(-18 + t*36), 0)
# tiang + tali
for x in (-2.2, -1.1, 0, 1.1, 2.2):
    t = (x + 2.2) / 4.4
    z = 0.55 + math.sin(t * math.pi) * 0.55
    cyl(f"Post{x}", (x, bridge_y - 0.55, z + 0.45), 0.06, 0.9, WOOD2)
    cyl(f"PostB{x}", (x, bridge_y + 0.55, z + 0.45), 0.06, 0.9, WOOD2)

# ---------- bunga, jamur, daun jatuh ----------
flower_mats = [FLOWER_R, FLOWER_Y, FLOWER_W, FLOWER_P]
for i in range(22):
    x = random.uniform(-5.5, 5.5); y = random.uniform(-6, 2)
    if abs(x - math.sin(y*0.18)*0.9) < 1.5: continue
    cyl(f"Stem{i}", (x, y, 0.28), 0.03, 0.55, STEM)
    c = sphere(f"Flower{i}", (x, y, 0.6), (0.14, 0.14, 0.14), flower_mats[i % 4])
    for a in range(5):
        ang = a * 1.256
        sphere(f"Petal{i}_{a}", (x + math.cos(ang)*0.16, y + math.sin(ang)*0.16, 0.6), (0.09, 0.09, 0.05), flower_mats[i % 4])
for (x, y, s) in [(-3.6,-3.4,1.0), (3.8,-4.6,0.8), (-4.8,1.2,0.9)]:
    cyl(f"MushStem{x}", (x, y, 0.22), 0.12*s, 0.45*s, FLOWER_W)
    cone(f"MushCap{x}", (x, y, 0.5*s), 0.32*s, 0.35*s, MUSH_R)

# ---------- awan ----------
clouds = []
for i, (x, y, z, s) in enumerate([(-7, 6, 8, 1.4), (2, 10, 9.5, 1.8), (7, 4, 7.5, 1.2), (-3, 13, 10, 1.5)]):
    e = bpy.data.objects.new(f"CloudEmpty{i}", None)
    bpy.context.collection.objects.link(e); e.location = (x, y, z)
    for j, (dx, dz, r) in enumerate([(0,0,1.0),(0.9,0.15,0.7),(-0.9,0.1,0.75),(0.3,0.35,0.6)]):
        o = sphere(f"Cloud{i}_{j}", (dx*s, 0, dz*s), (r*s, r*s*0.6, r*s*0.55), CLOUD)
        o.parent = e
    clouds.append(e)

# ---------- burung ----------
# Sayap merentang ke samping (sumbu Y, tegak lurus arah terbang X) + badan
# memanjang, supaya dari kamera tidak terlihat seperti garis tipis.
birds = []
bird_wings = []
for i, (x, y, z) in enumerate([(-4, 2, 6.5), (-2, 5, 7.2), (3, 0, 6.0)]):
    e = bpy.data.objects.new(f"BirdEmpty{i}", None)
    bpy.context.collection.objects.link(e); e.location = (x, y, z)
    body = sphere(f"BirdBody{i}", (0, 0, 0), (0.32, 0.11, 0.10), BIRD_M)
    body.parent = e
    for sgn in (-1, 1):
        w = cube(f"Wing{i}_{sgn}", (0, sgn*0.28, 0), (0.14, 0.30, 0.04), BIRD_M)
        w.parent = e
        bird_wings.append((w, sgn))
    birds.append(e)

# kupu-kupu
butterflies = []
for i, (x, y, z) in enumerate([(-2.5, -3.5, 1.2), (2.0, -4.5, 1.0), (1.5, 1.5, 1.4)]):
    e = bpy.data.objects.new(f"Butterfly{i}", None)
    bpy.context.collection.objects.link(e); e.location = (x, y, z)
    for sgn in (-1, 1):
        w = cube(f"BFlyWing{i}_{sgn}", (sgn*0.16, 0, 0), (0.16, 0.12, 0.02), BUTTER)
        w.parent = e
    butterflies.append(e)

# ---------- ANIMASI (keyframe) ----------
# pohon bergoyang
for idx, e in enumerate(swayers):
    ph = idx * 0.7
    key(e, 1, rot=(0, 0, 0))
    key(e, 100, rot=(0.035*math.sin(ph), 0.02, 0))
    key(e, 200, rot=(-0.03*math.sin(ph), -0.02, 0))
    key(e, 300, rot=(0, 0, 0))
# awan bergerak
for idx, e in enumerate(clouds):
    x0, y0, z0 = e.location
    key(e, 1, loc=(x0-3, y0, z0))
    key(e, 300, loc=(x0+3, y0, z0))
# burung terbang melintas
for idx, e in enumerate(birds):
    x0, y0, z0 = e.location
    key(e, 1, loc=(x0-6, y0, z0))
    key(e, 150, loc=(x0, y0+1, z0+0.4))
    key(e, 300, loc=(x0+6, y0+2, z0))
# sayap mengepak (putar sumbu X, cermin kiri-kanan)
for wobj, sgn in bird_wings:
    for fr, ang in [(1, 0.30), (75, 0.05), (150, 0.30), (225, 0.05), (300, 0.30)]:
        key(wobj, fr, loc=(0, sgn*0.28, 0), rot=(sgn*ang, 0, 0))
# kupu-kupu berputar di atas bunga
for idx, e in enumerate(butterflies):
    x0, y0, z0 = e.location
    key(e, 1, loc=(x0, y0, z0), rot=(0,0,0))
    key(e, 150, loc=(x0+0.8, y0+0.6, z0+0.5), rot=(0,0,0.6))
    key(e, 300, loc=(x0, y0, z0), rot=(0,0,0))
# air terjun: tirai bergerak turun (skala/posisi kecil)
key(fall, 1, loc=(0.5, 8.6, 1.7))
key(fall, 150, loc=(0.5, 8.6, 1.55))
key(fall, 300, loc=(0.5, 8.6, 1.7))
key(fall2, 1, loc=(0.5, 8.55, 1.15))
key(fall2, 150, loc=(0.5, 8.55, 1.0))
key(fall2, 300, loc=(0.5, 8.55, 1.15))

# ---------- kamera orbit lambat ----------
bpy.ops.object.camera_add(location=(-2.6, -14.5, 3.4))
cam = bpy.context.object; cam.name = "Camera"
cam.data.lens = 28
S.camera = cam
def cam_key(frame, loc):
    cam.location = loc
    look_at(cam, (0.3, 2.0, 2.0))
    cam.keyframe_insert(data_path="location", frame=frame)
    cam.keyframe_insert(data_path="rotation_euler", frame=frame)
cam_key(1, (-2.6, -14.5, 3.4))
cam_key(150, (0.0, -14.0, 3.8))
cam_key(300, (2.6, -14.5, 3.4))

bpy.ops.wm.save_as_mainfile(filepath=BLEND)
print("SAVED", BLEND, "objects:", len(bpy.data.objects))
