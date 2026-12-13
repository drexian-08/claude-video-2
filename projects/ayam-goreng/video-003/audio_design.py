#!/usr/bin/env python3
"""Original 43s energetic electronic soundtrack + timed SFX for AYAM GORENG 003."""
import math, random, wave
from array import array
SR=48000; D=43.0; N=int(SR*D); rng=random.Random(33003); out=array('h')
pi2=2*math.pi
# 132 BPM, four-on-the-floor kick, snare/clap, hats, driving synth bass and bright arpeggio.
bpm=132; beat=60/bpm; bar=beat*4
kick_times=[i*beat for i in range(int(D/beat)+1)]
snare_times=[(i+1)*beat*2 for i in range(int(D/(beat*2)))]
hat_times=[i*beat/2 for i in range(int(D/(beat/2))+1)]
fx_events=[(0.1,"impact",1.0),(4.7,"whoosh",.8),(8.0,"impact",.7),(13.0,"zap",.6),(17.5,"whoosh",.8),(22.0,"impact",.8),(28.0,"whoosh",.9),(34.0,"impact",.8),(40.8,"chime",1.4)]
def env(t,decay): return math.exp(-max(0,t)*decay)
for n in range(N):
 t=n/SR; music=0.0
 # Strong rhythmic kick with a short pitch drop.
 for st in kick_times:
  x=t-st
  if 0<=x<.22:
   f=48+95*math.exp(-x*28)
   music += .42*math.sin(pi2*f*x)*env(x,17)
 # Snare/clap on backbeat.
 for st in snare_times:
  x=t-st
  if 0<=x<.18:
   noise=rng.uniform(-1,1)
   music += .14*noise*env(x,25)+.08*math.sin(pi2*190*x)*env(x,22)
 # Closed hi-hat eighth notes.
 for st in hat_times:
  x=t-st
  if 0<=x<.045:
   music += .035*rng.uniform(-1,1)*env(x,85)
 # Driving bass: pulsing minor-key notes.
 step=int(t/beat)%8
 notes=(55.0,55.0,65.41,55.0,73.42,65.41,49.0,65.41)
 f=notes[step]
 bass_env=.5+.5*math.sin(pi2*(t%beat)/beat)
 music += .105*math.sin(pi2*f*t)*(.45+.55*bass_env)
 # Bright syncopated synth arpeggio, with restrained harmonic layers.
 arp=(220.0,261.63,329.63,392.0,329.63,261.63,293.66,349.23)
 af=arp[int(t/(beat/2))%8]
 phase=t%(beat/2)
 music += .038*math.sin(pi2*af*t)*math.exp(-phase*5)
 music += .018*math.sin(pi2*(af*2)*t)*math.exp(-phase*7)
 # Rising energy accents at section transitions.
 fx=0.0
 for st,kind,strength in fx_events:
  x=t-st
  if 0<=x<1.15:
   if kind=="impact":
    fx += strength*.24*math.sin(pi2*(42+70*math.exp(-x*9))*x)*env(x,6)
   elif kind=="whoosh":
    fx += strength*.07*rng.uniform(-1,1)*math.sin(math.pi*x/1.15)**2
   elif kind=="zap":
    fx += strength*.10*math.sin(pi2*(500+1000*x)*x)*env(x,3)
   elif kind=="chime":
    fx += strength*.08*(math.sin(pi2*659.25*x)+.6*math.sin(pi2*987.77*x))*env(x,3)
 # Full, energetic mix; fades only at beginning/end.
 fade=min(1,t/.35,(D-t)/1.0)
 v=max(-.88,min(.88,(music*.78+fx)*max(0,fade)))
 out.append(int(v*32767))
with wave.open("audio-design.wav","wb") as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(out.tobytes())
print("Generated 43s original 132 BPM energetic soundtrack and timed sound effects.")
