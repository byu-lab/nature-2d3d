# render_frames.py — render 5 frame preview untuk scene Lembah Hijau.
# Dipakai oleh GitHub Actions (workflow "Render 3D") dan bisa juga lokal.
# Frame: 1, 75, 150, 225, 300. Resolusi penuh dari scene (1080x1920, Cycles).
# Path relatif terhadap folder script ini (repo root), supaya jalan
# di komputer lokal maupun di GitHub Actions.
import os
import bpy

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

bpy.ops.wm.open_mainfile(filepath=os.path.join(BASE_DIR, "scene.blend"))
scene = bpy.context.scene
os.makedirs(os.path.join(BASE_DIR, "frames"), exist_ok=True)
for f in (1, 75, 150, 225, 300):
    scene.frame_set(f)
    scene.render.filepath = os.path.join(BASE_DIR, "frames", "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
    print("RENDERED frame %d" % f)
print("ALL FRAMES DONE")
