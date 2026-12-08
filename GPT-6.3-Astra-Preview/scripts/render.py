"""Blender en segundo plano. Usa OptiX si existe. No modifica las preferencias del usuario."""
from pathlib import Path
import bpy,sys
P=Path(__file__).resolve().parent.parent
sc=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences
sc.cycles.device='CPU';sc.cycles.denoiser='OPENIMAGEDENOISE'
try:
    prefs.compute_device_type='OPTIX';prefs.refresh_devices()
    for d in prefs.devices:d.use=d.type=='OPTIX'
    if any(d.use for d in prefs.devices):sc.cycles.device='GPU';sc.cycles.denoiser='OPTIX'
except Exception as e:print('CPU',e)
sc.render.resolution_percentage=100;sc.render.use_persistent_data=True
sc.render.dither_intensity=.38
sc.render.image_settings.compression=19
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.use_overwrite=True
sc.render.use_placeholder=False
sc.render.filepath=str(P/'trabajo'/'fotogramas')+'/'
Path(sc.render.filepath).mkdir(parents=True,exist_ok=True)
print('Motor:',sc.cycles.device,sc.cycles.denoiser,flush=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'foto' in args:
    sc.frame_set(480);sc.render.resolution_percentage=200;sc.cycles.samples=112;sc.cycles.adaptive_min_samples=32
    sc.cycles.adaptive_threshold=.025;sc.render.use_motion_blur=False
    sc.render.filepath=str(P/'entrega'/'CCGT_4K.png')
    bpy.ops.render.render(write_still=True)
else:
    if len(args)==2:sc.frame_start=int(args[0]);sc.frame_end=int(args[1])
    sc.cycles.samples=40;sc.cycles.adaptive_min_samples=8;sc.cycles.adaptive_threshold=.052
    bpy.ops.render.render(animation=True)
