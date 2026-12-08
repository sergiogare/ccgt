"""Vincular la pista al secuenciador y hacer el proyecto independiente de rutas externas."""
from pathlib import Path
import bpy
P=Path(__file__).resolve().parent.parent
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
v=s.sequence_editor or s.sequence_editor_create()
name='CCGT   /   Efectos de montaje'
for old in list(v.strips):
    if old.name==name:v.strips.remove(old)
strip=v.strips.new_sound(name,str(P/'escena/CCGT_Foley.wav'),channel=1,frame_start=1)
strip.volume=1.
strip.sound.filepath='//CCGT_Foley.wav'
if not strip.sound.packed_file:strip.sound.pack()
s.render.use_sequencer=False
s.sync_mode='AUDIO_SYNC'
s.render.dither_intensity=.38;s.cycles.samples=40;s.cycles.adaptive_threshold=.052
s.render.image_settings.compression=19
s.render.filepath='//../trabajo/fotogramas/'
s.frame_set(464)
for file in [P/'LEEME.txt',P/'scripts/sonido.py',P/'scripts/render.py',P/'scripts/verificar.py',P/'scripts/comprobar_paneles.py',P/'scripts/empaquetar.py',P/'scripts/validar_entrega.py']:
    if file.name not in bpy.data.texts:bpy.data.texts.load(str(file),internal=True)
bpy.ops.file.make_paths_relative()
bpy.ops.file.pack_all()
print('Secuencia',strip.frame_final_start,strip.frame_final_end,strip.sound.name,strip.sound.packed_file.size)
print('Texturas',[(i.name,i.packed_file.size if i.packed_file else 0) for i in bpy.data.images if i.users])
assert strip.frame_final_duration==480
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE' and i.users)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'escena/CCGT.blend'),compress=True,relative_remap=False)
