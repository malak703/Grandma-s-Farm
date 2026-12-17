"""Original 64-second piano/plucked-string miniature. No external samples or packages."""
from pathlib import Path
import math, wave, struct, json
R=Path(__file__).resolve().parents[1]
rate=22050; duration=64; samples=[0.0]*(rate*duration)
def note(midi,start,length,volume,piano=True):
 f=440*2**((midi-69)/12)
 for j in range(int(rate*length)):
  i=int(start*rate)+j
  if i>=len(samples):break
  t=j/rate
  env=min(1,t/.012)*math.exp(-t/(1.1 if piano else .55))*min(1,(length-t)/.15)
  tone=math.sin(2*math.pi*f*t)+.24*math.sin(2*math.pi*f*2.002*t)*math.exp(-t*2)+.10*math.sin(2*math.pi*f*3*t)*math.exp(-t*4)
  samples[i]+=volume*env*tone
chords=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
melody=[72,76,79,76,74,72,69,67,69,72,76,72,67,64,62,60]
for bar in range(16):
 chord=chords[(bar//2)%4]
 for beat in range(8):note(chord[beat%4],bar*4+beat*.5,2.3,.09,False)
 note(chord[0]-12,bar*4,3.8,.10)
 note(melody[bar],bar*4+.15,3.6,.17)
 if bar%2==0:note(melody[bar]-2,bar*4+2.3,1.5,.07)
peak=max(abs(x) for x in samples)
out=R/'public/assets/audio/music/grandmas-letter.wav'
with wave.open(str(out),'wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate)
 w.writeframes(b''.join(struct.pack('<h',int(x/peak*22000*min(1,i/rate/2,(len(samples)-i)/rate/3))) for i,x in enumerate(samples)))
p=R/'public/assets/audio/music/tracks.json'
d=json.loads(p.read_text(encoding='utf-8'))
for track in d['tracks']:
 track['gain']=min(track['gain'],.72)
 track['moods']=[m for m in track['moods'] if m!='title']
d['tracks']=[t for t in d['tracks'] if t['moods']]
d['tracks'].insert(0,dict(id='grandmas-letter',file='grandmas-letter',format='wav',title='A Letter Among the Seeds',artist='Grandma’s Last Garden',by='Original synthesized piano and plucked strings',url='',licence='Original project composition',licenceUrl='',moods=['title','day','evening','night'],gain=.7,seconds=64,key=0))
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
print('Wrote original piano/plucked-string score:',out)
