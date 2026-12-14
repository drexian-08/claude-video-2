#!/usr/bin/env python3
import re,math,wave
from array import array
def ts(s):
 h,m,rest=s.split(':');sec,ms=rest.split(',');return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
raw=open('narration.srt',encoding='utf-8').read();blocks=re.split(r'\n\s*\n',raw.strip());words=[]
for block in blocks:
 lines=block.splitlines()
 if len(lines)<3 or '-->' not in lines[1]: continue
 a,b=[ts(x.strip()) for x in lines[1].split('-->')]
 toks=re.findall(r"[^\s]+",' '.join(lines[2:]).strip())
 if not toks: continue
 weights=[max(1,len(re.sub(r'[^\w]','',w))) for w in toks];total=sum(weights);cur=a
 for w,weight in zip(toks,weights):
  dur=(b-a)*weight/total;words.append({'t':cur,'end':cur+dur,'w':w});cur+=dur
def ass_time(x):
 cs=round(x*100);return f'{cs//360000}:{(cs//6000)%60:02d}:{(cs//100)%60:02d}.{cs%100:02d}'
header='''[Script Info]
Title: AYAM GORENG Video 017 Animated Word Subtitles
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,Arial,54,&H00FFFFFF,&H0000A5FF,&H00101018,&HB9000000,-1,0,0,0,100,100,0,0,3,3,2,2,55,55,250,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
'''
events=[]
# Render one ASS dialogue per four-word caption group instead of repeating
# the same four words once for every active word. This greatly reduces
# libass work while preserving timed orange-word emphasis and pop animation.
for base in range(0,len(words),4):
 group=words[base:min(base+4,len(words))]
 line_start=group[0]['t']; line_end=group[-1]['end']
 parts=[]
 for item in group:
  safe=item['w'].replace('\\\\','\\\\\\\\').replace('{','\\\\{').replace('}','\\\\}')
  a=max(0,round((item['t']-line_start)*1000))
  b=max(a+1,round((item['end']-line_start)*1000))
  pop_end=a+110; settle_end=a+220
  parts.append(
   r'{\\c&H00FFFFFF&'
   +f'\\\\t({a},{a+1},\\\\c&H0000B5FF&)'
   +f'\\\\t({b},{b+1},\\\\c&H00FFFFFF&)'
   +f'\\\\t({a},{pop_end},\\\\fscx118\\\\fscy118)'
   +f'\\\\t({pop_end},{settle_end},\\\\fscx100\\\\fscy100)'
   +r'}'+safe
  )
 events.append(f'Dialogue: 0,{ass_time(line_start)},{ass_time(line_end)},Default,,0,0,0,,{{\\\\an2\\\\pos(540,1580)}}'+' '.join(parts))
with open('projects/ayam-goreng/video-017/subtitles.ass','w',encoding='utf-8') as f:f.write(header+'\n'.join(events)+'\n')
sr=48000;n=sr*67;buf=array('h',[0])*n
for item in words:
 start=int(item['t']*sr)
 for j in range(int(.045*sr)):
  k=start+j
  if k>=n:break
  x=j/sr;val=(math.sin(2*math.pi*(1050-650*x/.045)*x)*math.exp(-x*85)*.10+(1 if j<120 else -1)*math.exp(-x*180)*.03)
  buf[k]+=int(max(-.8,min(.8,val))*32767)
with wave.open('subtitle-pop.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes(buf.tobytes())
print('Generated',len(words),'word-synced subtitle cues with pop SFX.')
