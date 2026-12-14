# Trilha original: pad suave + arpejo tipo piano + baixo, D maior, 72 bpm (I-vi-IV-V)
import numpy as np,wave
SR=44100;DUR=86.94;BPM=72;beat=60/BPM;bar=4*beat
N=int(SR*DUR);t=np.arange(N)/SR
def hz(m):return 440*2**((m-69)/12)
# acordes (midi): D, Bm, G, A  (2 compassos cada? 1 compasso cada para mais movimento)
chords=[[50,57,62,66,69],[47,54,59,62,66],[43,55,59,62,67],[45,52,57,61,64]]
roots=[38,35,43,33]
out=np.zeros(N)
def env_adsr(n,a,r):
    e=np.ones(n);ai=min(n,int(a*SR));ri=min(n,int(r*SR))
    if ai:e[:ai]=np.linspace(0,1,ai)
    if ri:e[-ri:]*=np.linspace(1,0,ri)
    return e
nbars=int(np.ceil(DUR/bar))+1
# pad
for b in range(nbars):
    s=int(b*bar*SR);e=min(N,int((b+1)*bar*SR)+int(0.8*SR))
    if s>=N:break
    n=e-s;tt=np.arange(n)/SR;ch=chords[b%4];sig=np.zeros(n)
    for m in ch[1:]:
        f=hz(m)
        for d in (-0.12,0.12):
            ff=f*2**(d/12)
            sig+=np.sin(2*np.pi*ff*tt)+0.25*np.sin(2*np.pi*2*ff*tt)
    sig*=env_adsr(n,1.2,1.0)*0.018
    out[s:e]+=sig
# arpejo (colcheias) a partir do compasso 1
pattern=[0,2,3,4,3,2,1,2]
for b in range(1,nbars):
    ch=chords[b%4]
    for k in range(8):
        st=(b*bar+k*beat/2)
        s=int(st*SR)
        if s>=N:break
        n=min(N-s,int(1.6*SR));tt=np.arange(n)/SR
        f=hz(ch[pattern[k]]+12)
        tone=np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*6)+0.12*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*9)
        envp=np.exp(-tt*3.2)*np.minimum(1,tt/0.004)
        vel=0.9 if k%2==0 else 0.7
        out[s:s+n]+=tone*envp*0.05*vel
# baixo
for b in range(2,nbars):
    for half in (0,1):
        s=int((b*bar+half*2*beat)*SR)
        if s>=N:break
        n=min(N-s,int(2*beat*SR));tt=np.arange(n)/SR;f=hz(roots[b%4])
        out[s:s+n]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*1.2)*np.minimum(1,tt/0.01)*0.06
# reverb simples (convolucao com ruido decaindo)
ir_n=int(2.2*SR);ir=np.random.default_rng(7).standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR*3.0);ir/=np.sqrt((ir**2).sum())
from numpy.fft import rfft,irfft
L=1<<int(np.ceil(np.log2(N+ir_n)))
wet=irfft(rfft(out,L)*rfft(ir,L),L)[:N]
mix=out*0.75+wet*0.45
# fades
fi=int(2.0*SR);fo=int(3.0*SR);mix[:fi]*=np.linspace(0,1,fi)**2;mix[-fo:]*=np.linspace(1,0,fo)
mix/=np.max(np.abs(mix))*1.12
st=np.stack([mix,np.roll(mix,int(0.011*SR))],1)
w=wave.open('/tmp/vid/musica.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
print('ok')
