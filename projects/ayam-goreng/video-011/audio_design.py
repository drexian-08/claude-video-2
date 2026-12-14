#!/usr/bin/env python3
import math,random,wave
from array import array
SR=48000;D=43;N=SR*D;r=random.Random(33011);o=array('h');P=2*math.pi;b=60/132
events=[(.2,'impact',.9),(6,'whoosh',.8),(13,'spark',.8),(19,'drop',.8),(25,'rumble',.7),(32,'impact',.8),(38,'rise',.8)]
for n in range(N):
 t=n/SR;beat=t/b;phase=t%b;m=0.
 if phase<.18:m+=.42*math.sin(P*(48+85*math.exp(-phase*26))*phase)*math.exp(-phase*15)
 if beat%2<.16:m+=.10*r.uniform(-1,1)*math.exp(-(beat%2)*20)
 if beat%0.5<.035:m+=.025*r.uniform(-1,1)
 bass=(55,55,65.4,73.4,65.4,82.4,73.4,65.4)[int(beat)%8];m+=.12*math.sin(P*bass*t)*(.55+.45*math.sin(P*phase/b))
 arp=(220,277,330,415,330,277,370,440);af=arp[int(beat*2)%8];ph=t%(b/2);m+=.05*math.sin(P*af*t)*math.exp(-ph*5)
 fx=0.
 for st,k,v in events:
  x=t-st
  if 0<=x<2.8:
   if k=='impact':fx+=v*.18*math.sin(P*(48+55*math.exp(-x*8))*x)*math.exp(-x*5)
   elif k=='whoosh':fx+=v*.07*r.uniform(-1,1)*math.sin(math.pi*x/2.8)**2
   elif k=='spark':fx+=v*.07*(math.sin(P*880*x)+math.sin(P*1320*x))*.5*math.exp(-x*2)
   elif k=='drop':fx+=v*.10*math.sin(P*(600-450*x/2.8)*x)*math.exp(-x*1.5)
   elif k=='rumble':fx+=v*.12*r.uniform(-1,1)*math.exp(-x*1.2)+v*.06*math.sin(P*38*x)*math.exp(-x)
   else:fx+=v*.08*r.uniform(-1,1)*math.sin(math.pi*x/2.8)**2
 fade=max(0,min(1,t/.35,D-t));o.append(int(max(-.9,min(.9,(m*.82+fx)*fade))*32767))
with wave.open('audio-design.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
print('Generated energetic 132 BPM score, dream shimmer, transition whooshes and memory fade SFX.')
