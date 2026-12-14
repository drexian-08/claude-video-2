#!/usr/bin/env python3
import math,random,wave
from array import array
SR=48000;D=55;N=SR*D;r=random.Random(33017);o=array('h');P=2*math.pi;b=60/132
events=[(.2,'impact',.9),(7,'water',.9),(14,'whoosh',.8),(21,'deep',.9),(28,'night',.8),(35,'whoosh',.8),(50,'impact',.6)]
for n in range(N):
 t=n/SR;beat=t/b;phase=t%b;m=0.
 if phase<.18:m+=.40*math.sin(P*(48+85*math.exp(-phase*26))*phase)*math.exp(-phase*15)
 if beat%2<.16:m+=.09*r.uniform(-1,1)*math.exp(-(beat%2)*20)
 if beat%0.5<.035:m+=.022*r.uniform(-1,1)
 bass=(55,55,65.4,73.4,65.4,82.4,73.4,65.4)[int(beat)%8];m+=.11*math.sin(P*bass*t)*(.55+.45*math.sin(P*phase/b))
 arp=(220,277,330,415,330,277,370,440);af=arp[int(beat*2)%8];ph=t%(b/2);m+=.045*math.sin(P*af*t)*math.exp(-ph*5)
 fx=0.
 for st,k,v in events:
  x=t-st
  if 0<=x<3.2:
   env=math.exp(-x*1.8)
   if k=='impact':fx+=v*.17*math.sin(P*(48+55*math.exp(-x*8))*x)*math.exp(-x*5)
   elif k=='water':fx+=v*.12*r.uniform(-1,1)*math.sin(math.pi*x/3.2)*math.exp(-x*.7)+v*.08*math.sin(P*42*x)*env
   elif k=='whoosh':fx+=v*.055*(r.uniform(-1,1)*.6+math.sin(P*(90+15*math.sin(x))*x)*.4)*env
   elif k=='night':fx+=v*.035*(math.sin(P*880*x)+math.sin(P*1320*x))*.5*env
   else:fx+=v*.06*math.sin(P*110*x)*env
 fade=max(0,min(1,t/.35,D-t));o.append(int(max(-.9,min(.9,(m*.82+fx)*fade))*32767))
with wave.open('audio-design.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
print('Generated cinematic 132 BPM score and forest ambience, leaf rustle, water and growth transition SFX.')
