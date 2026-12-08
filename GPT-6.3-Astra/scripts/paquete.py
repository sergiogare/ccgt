"""Copia portátil de la escena, recursos, guías y exportaciones. Omite cachés de render."""
import zipfile, pathlib
P=pathlib.Path(__file__).resolve().parent.parent
dest=P/'entrega/CCGT_proyecto.zip'
files=[P/'LEEME.txt',P/'README.md',P/'entrega/Koenigsegg_CCGT.mp4',P/'entrega/CCGT_4K.png']
for sub in ['fuentes','escena','scripts','capturas']:
    files.extend(sorted(p for p in (P/sub).iterdir() if p.is_file() and p.suffix.lower() in {'.png','.jpg','.jpeg','.fbx','.csv','.blend','.wav','.ps1','.py'}))
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    z.writestr('ccgt/trabajo/',b'')
    for p in files:z.write(p,arcname='ccgt/'+p.relative_to(P).as_posix())
with zipfile.ZipFile(dest) as z:
    assert z.testzip() is None
    assert {'ccgt/escena/CCGT.blend','ccgt/escena/CCGT_Foley.wav','ccgt/entrega/Koenigsegg_CCGT.mp4','ccgt/fuentes/CCGT_FINAL_MODEL.fbx','ccgt/LEEME.txt'}.issubset(z.namelist())
print(dest, len(files), 'archivos',dest.stat().st_size,'bytes')
