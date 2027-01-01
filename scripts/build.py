"""Render a trusted local lesson; no delivery or publishing."""
import argparse,base64,hashlib,json,os,shutil,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
home=Path(os.getenv('CHALK_HOME',Path.home()/'.cache/xiangyang-chalk-lab')).resolve()
def run(*args,**kwargs):
 return sp.run(list(map(str,args)),check=True,**kwargs)
def probe(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path]))
ap=argparse.ArgumentParser()
ap.add_argument('lesson',type=Path);ap.add_argument('out',type=Path)
ap.add_argument('--web-only',action='store_true')
ap.add_argument('--voice-only',action='store_true')
a=ap.parse_args();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
d=json.loads(a.lesson.read_text(encoding='utf8'))
def valid(v,n):
 if not isinstance(v,str) or not v.strip() or len(v)>n:raise ValueError(f'字段为空或超过 {n} 字: {v}')
for key,n in [('title',14),('subject',9),('topic',10),('source',10)]:valid(d[key],n)
for key,n,limit in [('question',3,17),('goals',3,15)]:
 if len(d[key])!=n:raise ValueError(key)
 for s in d[key]:valid(s,limit)
if len(d['steps'])!=6:raise ValueError('需要六步')
for row in d['steps']:
 if len(row)!=5:raise ValueError(row)
 for v,n in zip(row,[3,26,17,21,65]):valid(v,n)
model=d['model']
if model not in ['lung','cone','flow','custom']:raise ValueError('model')
custom=a.lesson.with_suffix('.js').read_text(encoding='utf8') if model=='custom' else ''
voice='zh-CN-YunyangNeural';rate='+6%';fps=30
buf=bytearray();starts=[];samples=24000;cache=out/'speech';cache.mkdir(exist_ok=True)
for i,row in enumerate(d['steps']):
 name=hashlib.sha256((voice+rate+row[-1]).encode()).hexdigest()[:20]
 f=cache/(name+'.mp3')
 if not f.exists():
  temp=f.with_suffix('.part')
  run(home/'env/bin/edge-tts','--voice',voice,'--rate='+rate,'--text',row[-1],'--write-media',temp)
  probe(temp);temp.replace(f)
 data=sp.check_output(['ffmpeg','-v','error','-i',f,'-ar',str(samples),'-ac','1','-f','s16le','-'])
 starts.append(len(buf)/(2*samples))
 n=max(120 if not i else 99,(len(data)+1599)//1600+ (21 if i==5 else 13))
 buf+=data.ljust(n*1600,b'\0')
starts.append(len(buf)/(2*samples))
print('Timeline:',starts,flush=True)
if a.voice_only:sys.exit()
audio=out/'voice.mp3'
run('ffmpeg','-y','-v','error','-f','s16le','-ar',samples,'-ac',1,'-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','44100','-b:a','128k',audio,input=buf)
html=(root/'assets/stage.html').read_text(encoding='utf8')
html=html.replace('/*CUSTOM*/',custom).replace('AUDIO64',base64.b64encode(audio.read_bytes()).decode()).replace('TIMELINE',json.dumps(starts)).replace('LESSONDATA',json.dumps(d,ensure_ascii=False).replace('<',r'\u003c'))
(out/'lesson.html').write_text(html,encoding='utf8')
frames=len(buf)//1600
run('node',root/'scripts/render.cjs',home,out,frames,'check' if a.web_only else 'film')
if not a.web_only:
 v=out/'render.mp4'
 streams=probe(v)['streams']
 video=next(s for s in streams if s['codec_type']=='video')
 sound=next(s for s in streams if s['codec_type']=='audio')
 if int(video['nb_frames'])!=frames or abs(float(sound['duration'])-starts[-1])>.12:raise ValueError('帧数或音画时长不符')
 run('ffmpeg','-v','error','-xerror','-i',v,'-f','null','-')
 v.replace(out/'lesson.mp4')
(out/'report.json').write_text(json.dumps(dict(title=d['title'],voice=voice,rate=rate,times=starts,frames=frames,web_only=a.web_only),ensure_ascii=False,indent=2))
