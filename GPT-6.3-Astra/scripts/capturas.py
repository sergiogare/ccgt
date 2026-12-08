"""Renderiza la galería a partir de la escena terminada, sin modificar el .blend."""
from pathlib import Path
from math import radians, sin, cos
import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
out = root / "capturas"
out.mkdir(exist_ok=True)
scene = bpy.context.scene
scene.frame_set(480)
cam = scene.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
cam.data.lens = 56
cam.data.sensor_width = 36
scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
scene.render.resolution_percentage = 100
scene.render.use_motion_blur = False
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.use_persistent_data = True
scene.cycles.samples = 80
scene.cycles.adaptive_min_samples = 16
scene.cycles.adaptive_threshold = .035
scene.cycles.device = 'CPU'
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
prefs = bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type = 'OPTIX'
    prefs.refresh_devices()
    for device in prefs.devices:
        device.use = device.type == 'OPTIX'
    if any(d.use for d in prefs.devices):
        scene.cycles.device = 'GPU'
        scene.cycles.denoiser = 'OPTIX'
except (TypeError, RuntimeError):
    pass

# Archivo, azimut, elevación, distancia, altura del objetivo, posición longitudinal.
views = [
    ('01-tres-cuartos', 36.5, 9.2, 8.04, .517, -.211),
    ('02-frente', 0, 5, 7.2, .54, -.08),
    ('03-lateral-izquierdo', 90, 4, 8.65, .53, -.085),
    ('04-tres-cuartos-trasero', 140, 13, 8.7, .56, .05),
    ('05-trasera', 180, 5, 7.35, .54, -.08),
    ('06-lateral-derecho', -90, 4, 8.65, .53, -.085),
    ('07-superior', 90, 90, 8.85, .53, -.085),
]
for name, az, el, dist, h, y in views:
    a, e = radians(az), radians(el)
    target = Vector((0, y, h))
    cam.location = target + dist * Vector((sin(a)*cos(e), -cos(a)*cos(e), sin(e)))
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    if el == 90:
        cam.rotation_euler = (0, 0, radians(90))
    scene.render.filepath = str(out / (name + '.png'))
    bpy.ops.render.render(write_still=True)
