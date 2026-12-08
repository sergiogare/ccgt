"""Foley creado por síntesis para la animación del CCGT. Sin grabaciones externas."""
from pathlib import Path
import csv, wave, math
import numpy as np
P=Path(__file__).resolve().parent.parent
SR=48000
length=20.
rng=np.random.default_rng(2007)
dst=np.zeros((int(length*SR),2),dtype=np.float64)
def tline(dur):return np.arange(round(dur*SR))/SR
def rand(a,b):return rng.uniform(a,b)
def band(t,lo,hi):
    n=len(t);f=np.fft.rfftfreq(n,1/SR);q=rng.standard_normal(len(f))+1j*rng.standard_normal(len(f))
    q*=np.minimum(1,(f/lo)**2)/np.sqrt(1+(f/hi)**8);q[0]=0
    y=np.fft.irfft(q,n=n)
    return y/(y.std()+1e-8)
def put(t,y,pan=0,level=1):
    idx=round(t*SR)
    if idx<0:y=y[-idx:];idx=0
    k=min(len(y),len(dst)-idx)
    if k<=1:return
    pan=min(1,max(-1,pan));angle=(pan+1)*math.pi/4
    dst[idx:idx+k]+=y[:k,None]*np.array([math.cos(angle),math.sin(angle)])[None,:]*level
def sweep(time,duration,pan,level,body=1):
    t=tline(duration);p=t/duration
    env=np.sin(np.pi*p)**2.65
    layer=band(t,90,390*body)*.28+band(t,430,1500*body)*.088+band(t,1600,6700)*.014
    bed=band(t,52,105)*.28
    put(time-duration*.87,(layer*p**.6+bed*(1-p)**.7)*env,pan,level)
    put(time-duration*.82,band(t,220,880)*.055*env,-pan*.45,level)
def click(at,pan,amp,base,ring,kind='alloy'):
    t=tline(.47)
    a=rand(.84,1.12);low=base*a
    def env(att,dec):return (1-np.exp(-t/att))*np.exp(-t/dec)
    impact=np.sin(2*np.pi*(low*t+low*.005*(1-np.exp(-t/.006))))*env(.0016,.039)*.77
    impact+=band(t,low*.85,low*2.4)*env(.00095,.022)*.46
    impact+=band(t,410,1270)*env(.00028,.009)*.22
    hi=rand(.85,1.18)
    if kind=='tyre':impact+=band(t,70,155)*env(.004,.064)*.31
    else:
        for mult,l,decay in [(1,.118,.038),(1.508,.073,.047),(2.376,.043,.054),(3.247,.033,.024),(4.103,.029,.02)]:
            impact+=np.sin(2*np.pi*mult*ring*hi*t)*l*env(.0008,decay)
        impact+=band(t,1820,6780)*env(.00018,.008)*.175
    put(at,impact,pan,amp)
    if kind!='tyre':
        u=tline(.075)
        latch=band(u,765,5200)*np.exp(-u/.0055)*.17+np.sin(2*np.pi*ring*1.78*u)*np.exp(-u/.012)*.054
        put(at+rand(.019,.045),latch,pan,amp*.82)
def torque(at,pan):
    t=tline(.17);p=t/.17
    x=band(t,330,3550)*.12+np.sin(2*np.pi*(896*t-1460*t**2))*.092
    put(at-.16,x*(np.sin(np.pi*p)**.65)*(.63+.37*np.cos(2*np.pi*43*t)),pan,.34)
    for i in range(3):click(at-.036+i*.018,pan,.083+.035*i,185,1730)
with open(P/'escena/secuencia.csv',encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
for row in rows:
    f=int(row['Encaje']);start=int(row['Entrada']);s=row['Colección'];name=row['Pieza o conjunto'];at=(f-1)/24
    pan=rand(-.29,.29)
    if any(x in name.lower() for x in ['delanter','capó','radiador','pedal','faro','óptica','splitter','volante','parabrisas','escudo']):pan=rand(-.61,-.3)
    if any(x in name.lower() for x in ['posterior','motor','colector','alerón','traser','caja','bloque','plénum','piloto trasero','difusor']):pan=rand(.31,.58)
    if 'Tuerca' in name:
        torque(at,pan);continue
    heavy=f in [50,62,73,79,92,102,137,182,217,231,253,272,286,300,310,321,362,366,376,391,405]
    v=rand(.17,.24) if heavy else rand(.055,.11)
    if 'Puerta' in name or 'Capó' in name:
        click(at-.046,pan,.09,154,1050);click(at+.01,pan,.285,70,485)
    elif s=='08':click(at,pan,.32,79,523,'tyre')
    elif s=='06':click(at,pan,v*.64,208,1705)
    elif 'Arnés' in name or 'Baquet' in name:click(at,pan,v,132,529,'tyre')
    elif s=='03':click(at,pan,v*1.29,151,1280)
    elif s=='02':click(at,pan,v*1.12,102,782)
    else:click(at,pan,v,83 if heavy else 144,485 if heavy else 998)
    if heavy or s in ('02','05','07','08'):
        sweep(at-.052,min(1.1,(f-start)/24*.6),pan,.164 if heavy else .058,rand(.79,1.16))
# Suspensión, fundido de aire y relé de las luces.
sweep(1.57,1.27,.02,.29,.77);sweep(18.26,1.52,.04,.35,.66)
click(18.303,0,.36,57,470,'tyre');click(18.342,.14,.097,112,664)
click(18.585,-.25,.092,239,1181)
t=tline(1.13)
put(18.262,np.sin(2*np.pi*(45*t+.24*(1-np.exp(-t/.047))))*(1-np.exp(-t/.014))*np.exp(-t/.247),0,.165)
for pan in [-.92,.92]:
    t=tline(length)
    noise=band(t,48,114)*.0055+band(t,223,635)*.00112+band(t,1620,3516)*.00018
    put(0,noise*np.sin(np.pi*t/length)**.75,pan)
# Reflexiones muy cortas, con un canal de retorno cruzado.
dry=dst.copy()
for delay,amount in [(.014,.075),(.021,.062),(.033,.041),(.053,.028),(.092,.022),(.135,.013)]:
    d=round(delay*SR);dst[d:]+=dry[:-d,::-1]*amount
for ch in range(2):
    t=tline(.63);ir=band(t,211,4600)*np.exp(-t/.112)*np.minimum(t/.038,1)
    ir/=np.linalg.norm(ir)
    nfft=2**math.ceil(math.log2(len(ir)+len(dry)))
    dst[:,ch]+=np.fft.irfft(np.fft.rfft(dry[:,1-ch],nfft)*np.fft.rfft(ir,nfft),nfft)[:len(dst)]*.137
dst[:int(.34*SR)]=0
dst[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]**2
dst=np.tanh(dst*1.9)
dst*=.797/np.max(abs(dst))
with wave.open(str(P/'escena/CCGT_Foley.wav'),'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.rint(dst*32767).astype('<i2').tobytes())
print('Estéreo',dst.shape,'Duración',len(dst)/SR,'RMS dBFS',20*np.log10(np.mean(dst**2)**.5))
