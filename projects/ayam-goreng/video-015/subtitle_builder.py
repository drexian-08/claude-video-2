#!/usr/bin/env python3
import re,json,math,wave,struct
from array import array
def ts(s):
 h,m,rest=s.split(':');sec,ms=rest.split(',');return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
raw=open('narration.srt',encoding='utf-8').read()
blocks=re.split(r'\n\s*\n',raw.strip())
words=[]
for block in blocks:
 lines=block.splitlines()
 if len(lines)<3 or '-->' not in lines[1]: continue
 a,b=[ts(x.strip()) for x in lines[1].split('-->')]
 phrase=' '.join(lines[2:]).strip()
 toks=re.findall(r"[^\s]+",phrase)
 if not toks: continue
 weights=[max(1,len(re.sub(r'[^\w]','',w))) for w in toks]
 total=sum(weights);cur=a
 for w,weight in zip(toks,weights):
  dur=(b-a)*weight/total
  words.append({'t':round(cur,3),'end':round(cur+dur,3),'w':w})
  cur+=dur
with open('projects/ayam-goreng/video-015/subtitle-data.js','w',encoding='utf-8') as f:f.write('window.SUBTITLE_WORDS='+json.dumps(words,ensure_ascii=False)+';')
# short, soft pop/click on every word entrance; mixed as its own track
sr=48000;n=sr*43;buf=array('h',[0])*n
for item in words:
 start=int(item['t']*sr)
 length=int(.045*sr)
 for j in range(length):
  k=start+j
  if k>=n:break
  x=j/sr
  val=(math.sin(2*math.pi*(1050-650*x/.045)*x)*math.exp(-x*85)*.11 + (1 if j<120 else -1)*math.exp(-x*180)*.035)
  buf[k]+=int(max(-.8,min(.8,val))*32767)
with wave.open('subtitle-pop.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes(buf.tobytes())
print('Subtitle word count:',len(words))
