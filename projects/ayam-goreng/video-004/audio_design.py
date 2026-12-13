#!/usr/bin/env python3
import math,random,wave
from array import array
SR=48000;D=43;N=SR*D;r=random.Random(33004);o=array('h');P=2*math.pi;b=60/132
events=[(.2,'thunder',.8),(5,'whoosh',.8),(10,'rain',.4),(15,'crackle',.9),(21,'zap',1),(28,'thunder',1),(34,'whoosh',.9),(39,'impact',.8)]
for n in range(N):
 t=n/SR;m=0.
 beat=t/b;phase=t%b
 if phase<.2:m+=.43*math.sin(P*(48+90*math.exp(-phase*27))*phase)*math.exp(-phase*16)
 if beat%2<.17:m+=.1*r.uniform(-1,1)*math.exp(-(beat%2)*20)
 if beat%0.5<.04:m+=.03*r.uniform(-1,1)
 notes=(55,55,65.4,73.4,65.4,82.4,73.4,65.4);f=notes[int(beat)%8]
 m+=.12*math.sin(P*f*t)*(.5+.5*math.sin(P*phase/b))
 arp=(220,277,330,415,330,277,370,440);af=arp[int(beat*2)%8];ph=t%(b/2)
 m+=.04*math.sin(P*af*t)*math.exp(-ph*5)+.018*math.sin(P*af*2*t)*math.exp(-ph*7)
 fx=0.
 for st,k,v in events:
  x=t-st
  if 0<=x<2.8:
   if k=='thunder':fx+=v*.12*r.uniform(-1,1)*math.exp(-x*1.4)+v*.05*math.sin(P*42*x)*math.exp(-x)
   elif k=='rain':fx+=v*.035*r.uniform(-1,1)
   elif k=='whoosh':fx+=v*.06*r.uniform(-1,1)*math.sin(math.pi*x/2.8)**2
   elif k=='crackle':fx+=v*.12*r.uniform(-1,1)*math.exp(-x*7)*(1 if r.random()>.82 else .12)
   elif k=='zap':fx+=v*.09*math.sin(P*(380+1300*x)*x)*math.exp(-x*2.5)
   elif k=='impact':fx+=v*.2*math.sin(P*(50+60*math.exp(-x*8))*x)*math.exp(-x*6)
 fade=max(0,min(1,t/.35,(D-t)))
 o.append(int(max(-.9,min(.9,(m*.8+fx)*fade))*32767))
with wave.open('audio-design.wav','wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
print('Generated 132 BPM energetic score with thunderstorm and electric SFX.')
