from pathlib import Path
import json,shutil,subprocess,struct
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent.parent
movie=P/'entrega/Koenigsegg_CCGT.mp4'
cover=P/'entrega/CCGT_4K.png'
frames=P/'trabajo/fotogramas'
def do(*cmd):return subprocess.check_output(list(map(str,cmd)))
info=json.loads(do('ffprobe','-v','error','-show_format','-show_streams','-of','json',movie))
v,a=info['streams'][:2]
assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1920,1080,'24/1',480)
assert (a['sample_rate'],a['channels'])==('48000',2)
assert abs(float(a['duration'])-20)<.025 and abs(float(v['duration'])-20)<.001
assert 'Ddiaz Design' in str(info['format']['tags'])
assert 'BY-NC-SA' in str(info['format']['tags'])
assert (len(list(frames.glob('????.png')))==480 and all((frames/f'{i:04d}.png').stat().st_size>1000 for i in range(1,481)))
with Image.open(cover) as im:
    assert im.size==(3840,2160)
    im.verify()
# Decodificación completa y comparación temporal. El inicio debe ser blanco neutro puro.
preroll=do('ffmpeg','-v','error','-xerror','-i',movie,'-frames:v','11','-pix_fmt','yuv420p','-f','rawvideo','-')
pr=np.frombuffer(preroll,dtype='uint8').reshape(11,1080*1920*3//2)
assert np.all(pr[:,:1920*1080]==235) and np.all(pr[:,1920*1080:]==128)
dec=do('ffmpeg','-v','error','-xerror','-i',movie,'-vf','scale=384:216:in_color_matrix=bt709:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
im=np.frombuffer(dec,dtype='uint8').reshape(-1,216,384,3)
assert len(im)==480
lum=im.mean(3);mask=lum<203
area=mask.mean((1,2))
assert np.all(area[21:]>.01)
assert np.all(mask[22:,:3,:]==0) and np.all(mask[22:,-3:,:]==0)
assert np.all(mask[22:,:,:3]==0) and np.all(mask[22:,:,-3:]==0)
dif=np.mean(np.abs(np.diff(lum,axis=0)),axis=(1,2))
sound=np.frombuffer(do('ffmpeg','-v','error','-xerror','-i',movie,'-vn','-f','f32le','-acodec','pcm_f32le','-'),dtype='<f4').reshape(-1,2)
assert np.all(np.isfinite(sound)) and np.max(np.abs(sound))<.999 and np.mean(sound**2)>1e-5
assert abs(len(sound)/48000-20)<.03
photo=np.asarray(Image.open(cover).convert('RGB').resize((384,216),Image.Resampling.LANCZOS),dtype=float)
assert np.abs(photo-im[-1]).mean()<5
out={'fotogramas':len(im),'fps':24,'dimensiones':[1920,1080],'duración':20,'blanco_inicial_verificado':11,'máxima_diferencia_media_entre_fotogramas':round(float(dif.max()),4),'par_de_mayor_cambio':[int(dif.argmax()+1),int(dif.argmax()+2)],'pico_audio_dBFS':round(float(20*np.log10(np.max(abs(sound)))),2),'audio_hz':48000,'canales':2,'imagen':[3840,2160],'diferencia_media_foto_y_cierre':float(np.abs(photo-im[-1]).mean())}
print(out)
(P/'trabajo/control_entrega.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
sheet=Image.new('RGB',(386*4,218*6),'#c2c3c4')
for k,i in enumerate([1,24,43,68,91,107,124,153,174,189,207,223,245,262,281,303,324,345,364,376,393,411,443,480]):
    tile=Image.fromarray(im[i-1]);d=ImageDraw.Draw(tile);d.text((4,4),str(i),fill='#33404f')
    sheet.paste(tile,(k%4*386,k//4*218))
sheet.save(P/'trabajo/contacto_final.jpg',quality=95)
