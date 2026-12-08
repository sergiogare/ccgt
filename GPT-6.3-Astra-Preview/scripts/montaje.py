from pathlib import Path
D=Path(__file__).resolve().parent
def run(file):
    script=D/file;exec(compile(script.read_text(encoding='utf-8-sig'),str(script),'exec'),globals())
run('estudio.py')
run('mecanica.py')
if 'prueba' in sys.argv:
    test('llantas',75,40)
    for i,o in O.items():o.hide_render=i not in list(range(16))+[29,44,110,120,123,223]+list(range(201,208))
    for k,obs in extra.items():
        if k.startswith(('nut','wheel')):
            for o in obs:o.hide_render=True
    pose(121,27,8.4,.48,63);test('mecanica',60,24)
else:run('animacion.py')
