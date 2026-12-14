#!/usr/bin/env python3
import math,random,wave,os
from array import array
SR=48000;D=float(os.getenv('VIDEO_DURATION','70'));N=int(SR*D);r=random.Random(18019);o=array('h');P=2*math.pi;b=60/118
events=[(.2,'impact',.9),(8,'whoosh',.8),(17,'soft',.8),(27,'whoosh',.8),(38,'impact',.7),(50,'soft',.5)]
for n in range(N):
 t=n/SR;beat=t/b;phase=t%b;m=0.
 if phase<.18:m+=.34*math.sin(P*(48+75*math.exp(-phase*24))*phase)*math.exp(-phase*14)
 bass=(55,55,65.4,73.4,65.4,82.4,73.4,65.4)[int(beat)%8];m+=.085*math.sin(P*bass*t)*(.55+.45*math.sin(P*phase/b))
 arp=(220,277,330,415,330,277,370,440);af=arp[int(beat*2)%8];ph=t%(b/2);m+=.035*math.sin(P*af*t)*math.exp(-ph*5)
 fx=0.
 for st,k,v in events:
  x=t-st
  if 0<=x<3.2:
   env=math.exp(-x*1.8)
   if k=='impact':fx+=v*.16*math.sin(P*(48+55*math.exp(-x*8))*x)*math.exp(-x*5)
   elif k in ('water','rain'):fx+=v*.10*r.uniform(-1,1)*math.sin(math.pi*x/3.2)*math.exp(-x*.7)+v*.06*math.sin(P*42*x)*env
   elif k=='whoosh':fx+=v*.05*(r.uniform(-1,1)*.6+math.sin(P*(90+15*math.sin(x))*x)*.4)*env
   else:fx+=v*.025*(math.sin(P*660*x)+math.sin(P*880*x))*.5*env
  if 0<=t<58 and k=='rain' and x>=0: pass
 fade=max(0,min(1,t/.35, (D-t)/2));o.append(int(max(-.9,min(.9,(m*.82+fx)*fade))*32767))
with wave.open('audio-design.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
