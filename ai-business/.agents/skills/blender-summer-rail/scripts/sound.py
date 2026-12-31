"""Synthesized countryside ambience, with no sample files."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
sr=48000
T=np.arange(sr*10)/sr
rng=np.random.default_rng(49)
def tone(f):
 return np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,T.shape))/sr)
def band(l,h):
 z=signal.sosfilt(signal.butter(3,[l,h],'bandpass',fs=sr,output='sos'),rng.normal(size=T.shape))
 return z/z.std()
def stereo(p,y):return np.stack([np.sqrt(1-p)*y,np.sqrt(p)*y],axis=1)
mix=np.zeros((T.size,2))
for i in range(2):
 mix[:,i]+=.012*band(270,1400)+.012*band(80,260)+.006*band(4300,7800)
# overlapping evening cicada phrases
for j,(start,p) in enumerate([(-1,.84),(.2,.23),(4,.73),(6.4,.13)]):
 t=T-start
 speed=np.maximum(t,0)
 phase=speed*5.5-.41*speed**2
 pulse=np.maximum(0,np.sin(2*np.pi*phase))**.68
 f=(2240+j*125)*(1+.042*np.sin(2*np.pi*phase-.83)-.021*speed)
 song=.45*tone(f)+.19*tone(2*f)+.12*tone(f+24)+.41*band(3250,5600)
 env=np.sin(np.clip(t/3.45,0,1)*np.pi)**1.55
 mix+=stereo(p,.044*env*(.28+.72*pulse)*song)
# passing electric train, wheel pairs over rail joints
u=T-5.16;pan=.5-.409*np.tanh(u*.53);vol=np.exp(-.19*u*u)
f=101-6*np.tanh(u*.59)
roar=.07*band(50,190)+.032*band(300,970)+.021*band(1200,3300)+.04*tone(f)+.014*tone(4.21*f)
for j in range(-6,7):
 for pair in [0,.119,.49,.609]:
  dt=T-(5.4+j*.935+pair)
  roar+=np.where(dt>=0,np.exp(-np.maximum(dt,0)*19),0)*(.092*band(300,580)+.051*band(65,151))
mix+=stereo(pan,roar*vol)
mix*=np.clip(np.minimum(T,10-T)*3,0,1)[:,None]
write('fields.wav',sr,np.int16(mix*22800/np.abs(mix).max()))
