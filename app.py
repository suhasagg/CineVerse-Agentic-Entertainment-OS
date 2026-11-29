from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
import json, os, uuid, threading, mimetypes, time, re, shutil, hmac, base64, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
from agents.creative import rights, render_runway
from agents.supervisor import run_graph, resume_graph, NATIVE
from memory.store import Memory, LAYERS
ROOT=Path(__file__).resolve().parent
DATA=Path(os.getenv('CINEVERSE_DATA',str(ROOT/'data'))).resolve(); DATA.mkdir(parents=True,exist_ok=True)
LOCK=threading.RLock(); DB=DATA/'state.json'
POOL=ThreadPoolExecutor(max_workers=2,thread_name_prefix="production")
MAX_PENDING=8
PASSWORD=os.getenv("CINEVERSE_WORKSPACE_PASSWORD", "")
DEFAULT={'projects':{},'assets':{},'rooms':{},'sources':[{'name':'Hollywood dataset 01','url':'https://photos.app.goo.gl/GY9AzU1WNC2EwTWQ6'},{'name':'Hollywood dataset 02','url':'https://photos.app.goo.gl/NdNDfB9NjzSBgWAo9'}]}
S=json.loads(DB.read_text()) if DB.exists() else DEFAULT
S.setdefault('audit',[])
MEMORY=Memory(DATA/'memory.sqlite')
COVER_MAP=json.loads((ROOT/'docs/COVER_MAP.json').read_text())
MEDIA_META={r['sha256']:r for r in json.loads((ROOT/'docs/MEDIA_MANIFEST.json').read_text())}
# Import actual Drive files by content hash, no archives or external links needed.
for f in sorted((ROOT/'bundled_media').glob('*/*')):
    if not f.is_file():continue
    digest=hashlib.sha256(f.read_bytes()).hexdigest(); aid=digest[:16]
    if aid not in S['assets']:
        category='Wrestling' if f.parent.name=='wwe' else 'Hollywood & game references'
        S['assets'][aid]={'id':aid,'name':f.name,'mime':mimetypes.guess_type(f.name)[0],'path':str(f),'url':'/media/'+aid,'bytes':f.stat().st_size,'notes':[],'role':'Reference','sha256':digest,'collection':category,'source':'Google Drive/media/'+('WWE' if f.parent.name=='wwe' else 'HollywoodMoviesVideoGamesNFTProduct'),'rightsStatus':'Unverified — private reference'}

for a in S['assets'].values():
    a.setdefault('notes',[]); a.setdefault('role','Reference'); a['featureModes']=MEDIA_META.get(a.get('sha256'),{}).get('feature_modes',[])
for p in S['projects'].values(): p.setdefault('revision',1); p.setdefault('castMap',[]); p.setdefault('timeline',[]); p.setdefault('reviews',[])
for p in S['projects'].values():
    if p['status'] in ('planning','rendering'): p['status']='interrupted'
def save():
    tmp=DB.with_suffix('.tmp'); tmp.write_text(json.dumps(S,indent=2)); tmp.replace(DB)
def audit(action, target, detail=''):
    S['audit'].append({'time':time.time(),'action':action,'target':target,'detail':str(detail)[:200]}); S['audit']=S['audit'][-1000:]
def enqueue(pid,render=False):
    if sum(p['status'] in ('planning','rendering') for p in S['projects'].values())>MAX_PENDING: raise ValueError('Production queue full; try again later')
    POOL.submit(worker,pid,render)
def uid(): return uuid.uuid4().hex[:16]
def public_asset(a): return {k:v for k,v in a.items() if k!='path'}
def worker(pid, render=False):
    def log(name,status,message):
        with LOCK:
            S['projects'][pid]['logs'].append({'agent':name,'status':status,'message':message,'time':time.time()}); save()
    try:
        with LOCK: p=json.loads(json.dumps(S['projects'][pid])); assets=[S['assets'][a] for a in p['assets'] if a in S['assets']]
        if render:
            folder=DATA/'renders'/pid; folder.mkdir(parents=True,exist_ok=True)
            if render=='montage':
                from montage import render_montage
                render_montage(p,assets,folder,log)
            else: render_runway(p,assets,folder,log)
            with LOCK: S['projects'][pid]['video']='/render/'+pid+'/movie.mp4'; S['projects'][pid]['status']='rendered'; save()
        else:
            result=run_graph(p,log,MEMORY)
            with LOCK: S['projects'][pid]['plan']=result; S['projects'][pid]['status']='planned'; save()
    except Exception as e:
        # Avoid leaking provider headers or credentials through errors.
        log('Supervisor','failed',str(e)[:350]);
        with LOCK: S['projects'][pid]['status']='failed'; save()
class Handler(BaseHTTPRequestHandler):
    def authorized(self):
        if not PASSWORD: return True
        expected='Basic '+base64.b64encode(('cineverse:'+PASSWORD).encode()).decode()
        if hmac.compare_digest(self.headers.get('Authorization',''),expected): return True
        self.send_response(401); self.send_header('WWW-Authenticate','Basic realm="CineVerse workspace"'); self.end_headers(); return False
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Referrer-Policy','same-origin'); self.send_header('X-Frame-Options','DENY')
        super().end_headers()
    def send_json(self,obj,status=200):
        b=json.dumps(obj).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(b)
    def body(self,limit=1_000_000):
        n=int(self.headers.get('Content-Length','0'))
        if n<0 or n>limit: raise ValueError('Request too large')
        return self.rfile.read(n)
    def file(self,path):
        if not path.is_file(): return self.send_json({'error':'Not found'},404)
        size=path.stat().st_size; start=0; end=size-1; status=200
        r=self.headers.get('Range','')
        if r:
            m=re.fullmatch(r'bytes=(\d+)-(\d*)',r)
            if not m: self.send_response(416); self.end_headers(); return
            start=int(m[1]); end=min(int(m[2]) if m[2] else end,end)
            if start>end: self.send_response(416); self.end_headers(); return
            status=206
        self.send_response(status); self.send_header('Content-Type',mimetypes.guess_type(path.name)[0] or 'application/octet-stream'); self.send_header('Accept-Ranges','bytes'); self.send_header('Content-Length',str(end-start+1)); self.send_header('X-Content-Type-Options','nosniff')
        if status==206: self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        self.end_headers()
        with path.open('rb') as f:
            f.seek(start); remaining=end-start+1
            while remaining:
                chunk=f.read(min(remaining,65536));
                if not chunk: break
                self.wfile.write(chunk); remaining-=len(chunk)
    def do_GET(self):
        if not self.authorized(): return
        u=urlparse(self.path); p=u.path
        try:
            if p in ('/api/agents',):
                from agents.registry import SPECS
                from dataclasses import asdict
                return self.send_json({'agents':{k:asdict(v) for k,v in SPECS.items()}})
            if p=='/api/memory':
                pid=parse_qs(u.query).get('project',[''])[0]
                if pid not in S['projects']:return self.send_json({'error':'Missing production'},404)
                return self.send_json({'layers':{layer:MEMORY.get(pid,layer) for layer in LAYERS}})
            if p=='/api/state':
                with LOCK: return self.send_json({'projects':list(S['projects'].values()),'assets':[public_asset(a) for a in S['assets'].values()],'rooms':list(S['rooms'].values()),'sources':S['sources'],'ai':bool(os.getenv('LLM_API_KEY') and os.getenv('LLM_MODEL')),'render':bool(os.getenv('RUNWAY_API_KEY') and shutil.which('ffmpeg')),'googleClient':os.getenv('GOOGLE_CLIENT_ID',''),'audit':S['audit'][-100:],'montage':bool(shutil.which('ffmpeg')),'protected':bool(PASSWORD),'nativeGraph':NATIVE,'memoryLayers':list(LAYERS),'coverMap':COVER_MAP})
            if p.startswith('/media/'):
                a=S['assets'].get(p.split('/')[-1]); return self.file(Path(a['path'])) if a else self.send_json({'error':'Missing media'},404)
            if re.fullmatch(r'/render/[a-f0-9]{16}/movie.mp4',p): return self.file(DATA/'renders'/p.split('/')[2]/'movie.mp4')
            if p in ('/','/index.html'): return self.file(ROOT/'static/index.html')
            if p in ('/app.js','/style.css','/studio.js','/studio.css','/upgrade.js','/experiences.js','/experiences.css','/orchestration.js','/orchestration.css'): return self.file(ROOT/'static'/p[1:])
            return self.send_json({'error':'Not found'},404)
        except (BrokenPipeError,ConnectionResetError): pass
    def do_POST(self):
        if not self.authorized(): return
        u=urlparse(self.path); path=u.path
        try:
            # Local trusted workspace: reject cross-origin browser writes.
            origin=self.headers.get('Origin'); host=self.headers.get('Host')
            if origin and urlparse(origin).netloc!=host: return self.send_json({'error':'Cross-origin write blocked'},403)
            if path=='/api/upload':
                q=parse_qs(u.query); name=q.get('name',['asset'])[0][:160]; mime=self.headers.get('Content-Type','').split(';')[0]; ext={'image/jpeg':'.jpg','image/png':'.png','image/webp':'.webp','video/mp4':'.mp4','video/webm':'.webm'}.get(mime)
                if not ext: raise ValueError('Use JPEG, PNG, WebP, MP4 or WebM')
                b=self.body(30_000_000)
                signatures={'image/jpeg':b.startswith(b'\xff\xd8\xff'),'image/png':b.startswith(b'\x89PNG\r\n\x1a\n'),'image/webp':b[:4]==b'RIFF' and b[8:12]==b'WEBP','video/mp4':b[4:8]==b'ftyp','video/webm':b.startswith(b'\x1a\x45\xdf\xa3')}
                if not signatures[mime]: raise ValueError('File signature mismatch')
                aid=uid(); folder=DATA/'media'; folder.mkdir(exist_ok=True); dest=folder/(aid+ext); dest.write_bytes(b)
                a={'id':aid,'name':name,'mime':mime,'path':str(dest),'url':'/media/'+aid,'bytes':len(b),'notes':[],'role':'Reference','sha256':hashlib.sha256(b).hexdigest()}
                with LOCK: S['assets'][aid]=a; audit('media.import',aid,name); save()
                return self.send_json(public_asset(a),201)
            d=json.loads(self.body() or b'{}')
            with LOCK:
                if path=='/api/social/prepare':
                    p=S['projects'][d['id']]; platform=d.get('platform'); room=d.get('room'); allowed={'Facebook','WhatsApp','X','YouTube','Instagram','Discord','Reddit','Telegram','LinkedIn'}
                    if platform not in allowed:raise ValueError('Unknown platform')
                    if room and S['rooms'].get(room,{}).get('project')!=p['id']:raise ValueError('Invalid room')
                    if not p['published'] or rights(p) or d.get('approve') is not True:raise ValueError('Published production and explicit sharing approval required')
                    if p.get('requireApproval') and (p.get('plan',{}).get('approval',{}).get('status')!='approved' or p['plan']['approval'].get('revision')!=p.get('revision',1)): raise ValueError('Current revision requires explicit checkpoint approval')
                    caption=str(d.get('caption',''))[:2000];audit('social.prepare',p['id'],platform);save();return self.send_json({'platform':platform,'caption':caption,'room':room,'status':'approved to open composer; no post sent'})
                if path=='/api/memory/forget':
                    pid=d['id']; S['projects'][pid]
                    if S['projects'][pid]['status'] in ('planning','rendering'):raise ValueError('Wait for production to finish')
                    deleted=MEMORY.forget(pid,d['layer']);audit('memory.forget',pid,d['layer']);save();return self.send_json({'deleted':deleted})
                if path=='/api/project':
                    story=str(d.get('story','')).strip()[:6000]
                    if not story: raise ValueError('Enter a story')
                    pid=uid(); p={'id':pid,'title':str(d.get('title') or 'Untitled production')[:100],'story':story,'mode':str(d.get('mode','Hollywood Studio'))[:60],'cast':str(d.get('cast','Original cast'))[:500],'era':str(d.get('era','Contemporary'))[:100],'style':str(d.get('style','Cinematic'))[:100],'language':str(d.get('language','English'))[:60],'format':str(d.get('format','Cinema'))[:60],'scenes':max(2,min(6,int(d.get('scenes',3)))),'rights':d.get('rights') is True,'likeness':d.get('likeness') is True,'consent':d.get('consent') is True,'requireApproval':d.get('requireApproval') is True,'assets':[a for a in d.get('assets',[]) if a in S['assets']],'status':'planning','logs':[],'comments':[],'votes':0,'published':False,'created':time.time(),'revision':1,'castMap':[],'timeline':[],'reviews':[],'selfRole':str(d.get('selfRole',''))[:150],'creativeNotes':str(d.get('creativeNotes',''))[:1500]}
                    if sum(x['status'] in ('planning','rendering') for x in S['projects'].values())>=MAX_PENDING: raise ValueError('Production queue full')
                    S['projects'][pid]=p; audit('production.create',pid,p['title']); save(); enqueue(pid); return self.send_json(p,201)
                if path=='/api/room':
                    p=S['projects'][d['id']]; rid=uid(); room={'id':rid,'project':p['id'],'playing':False,'position':0,'updated':time.time(),'messages':[]}; S['rooms'][rid]=room; save(); return self.send_json(room,201)
                if path.startswith('/api/room/'):
                    room=S['rooms'][d['room']]
                    if path.endswith('/sync'): room.update(playing=d.get('playing') is True,position=max(0,float(d.get('position',0))),updated=time.time())
                    elif path.endswith('/chat'): room['messages'].append({'name':str(d.get('name','Guest'))[:50],'text':str(d.get('text',''))[:500]}); room['messages']=room['messages'][-100:]
                    else: raise ValueError('Unknown room action')
                    save(); return self.send_json(room)
                if path=='/api/asset/edit':
                    a=S['assets'][d['id']]; a['role']=str(d.get('role',a.get('role','Reference')))[:80]
                    if str(d.get('note','')).strip(): a.setdefault('notes',[]).append({'name':str(d.get('name','Guest'))[:50],'text':str(d['note'])[:1000],'time':time.time()})
                    audit('media.annotate',a['id'],a['role']); save(); return self.send_json(public_asset(a))
                p=S['projects'][d['id']]
                if path=='/api/approval':
                    if p['status']!='planned' or not isinstance(d.get('approved'),bool): raise ValueError('Explicit decision on a planned production required')
                    if d.get('revision')!=p.get('revision',1): return self.send_json({'error':'Stale revision'},409)
                    if rights(p) or not p.get('plan',{}).get('review',{}).get('pass'): raise ValueError('Rights and quality checks must pass')
                    p['plan']=resume_graph(p,d['approved'],lambda name,status,msg: p['logs'].append({'agent':name,'status':status,'message':msg,'time':time.time()}),MEMORY)
                    audit('approval.resume',p['id'],p['plan']['approval']['status']);save();return self.send_json(p)
                if path in ('/api/cast','/api/timeline','/api/review','/api/revise'):
                    if p['status'] in ('planning','rendering'): raise ValueError('Wait for active job to finish')
                    if int(d.get('revision',0))!=p.get('revision',1): return self.send_json({'error':'Another collaborator updated this project. Refresh and retry.'},409)
                    if path=='/api/cast':
                        if d.get('asset') not in p['assets']: raise ValueError('Select a project asset')
                        role=str(d.get('role','Supporting character'))[:150]; identity=str(d.get('identity','Original character'))[:100]
                        if identity in ('My likeness','Consenting person','Licensed performer') and not (p.get('likeness') and p.get('consent') and p.get('rights')): raise ValueError('Real likeness requires rights and consent on creative brief')
                        p.setdefault('castMap',[]).append({'asset':d['asset'],'role':role,'identity':identity})
                    elif path=='/api/timeline':
                        rows=d.get('items',[])
                        if not isinstance(rows,list) or not 1<=len(rows)<=12: raise ValueError('Timeline requires 1–12 items')
                        clean=[]
                        for r in rows:
                            if r['asset'] not in p['assets']: raise ValueError('Select project media only')
                            start=float(r.get('start',0)); duration=float(r.get('duration',3))
                            if not 0<=start<=3600 or not 0.5<=duration<=10: raise ValueError('Start 0–3600s; duration 0.5–10s')
                            clean.append({'asset':r['asset'],'start':start,'duration':duration,'caption':str(r.get('caption',''))[:100]})
                        p['timeline']=clean
                    elif path=='/api/review':
                        decision=d.get('decision');
                        if decision not in ('Approved','Changes requested'): raise ValueError('Invalid review')
                        p.setdefault('reviews',[]).append({'name':str(d.get('name','Guest'))[:50],'decision':decision,'note':str(d.get('note',''))[:1000],'time':time.time(),'revision':p.get('revision',1)})
                    elif path=='/api/revise':
                        text=str(d.get('story','')).strip()[:6000]
                        if not text: raise ValueError('Story required')
                        if sum(x['status'] in ('planning','rendering') for x in S['projects'].values())>=MAX_PENDING: raise ValueError('Queue full')
                        p['story']=text; p['published']=False; p['status']='planning'; p.pop('plan',None); p.pop('video',None); p['logs']=[]; enqueue(p['id'])
                    if p.get('requireApproval'): p['published']=False
                    p['revision']=p.get('revision',1)+1; audit(path[5:],p['id'],'revision '+str(p['revision'])); save(); return self.send_json(p)
                if path in ('/api/montage','/api/render','/api/publish'):
                    if not p.get('plan',{}).get('review',{}).get('pass'): raise ValueError('Production quality gate has not passed')
                    if p.get('requireApproval') and (p.get('plan',{}).get('approval',{}).get('status')!='approved' or p['plan']['approval'].get('revision')!=p.get('revision',1)): raise ValueError('Current revision requires explicit checkpoint approval')
                if path=='/api/montage':
                    if p['status'] not in ('planned','rendered','failed') or not p.get('timeline'): raise ValueError('Finish plan and save a media timeline')
                    if rights(p): raise ValueError(rights(p))
                    if d.get('confirmCost') is not True: raise ValueError('Confirm render')
                    if not shutil.which('ffmpeg'): raise ValueError('Install FFmpeg')
                    if sum(x['status'] in ('planning','rendering') for x in S['projects'].values())>=MAX_PENDING: raise ValueError('Queue full')
                    p['status']='rendering'; p['published']=False; enqueue(p['id'],'montage')
                elif path=='/api/render':
                    if p['status'] not in ('planned','failed') or 'plan' not in p: raise ValueError('Finish planning first')
                    if rights(p): raise ValueError(rights(p))
                    if d.get('confirmCost') is not True: raise ValueError('Confirm paid generation')
                    if not os.getenv('RUNWAY_API_KEY') or not shutil.which('ffmpeg'): raise ValueError('Configure Runway and FFmpeg')
                    if sum(x['status'] in ('planning','rendering') for x in S['projects'].values())>=MAX_PENDING: raise ValueError('Queue full')
                    p['status']='rendering'; p['published']=False; save(); enqueue(p['id'],True)
                elif path=='/api/comment': p['comments'].append({'name':str(d.get('name','Guest'))[:50],'text':str(d.get('text',''))[:1000]})
                elif path=='/api/vote': p['votes']+=1
                elif path=='/api/publish':
                    if rights(p) or d.get('confirmDistribution') is not True: raise ValueError('Distribution rights and consent must be confirmed')
                    p['published']=True
                elif path=='/api/unpublish': p['published']=False
                else: raise ValueError('Unknown action')
                audit(path[5:],p['id']); save(); return self.send_json(p)
        except (ValueError,KeyError,TypeError,AttributeError) as e: self.send_json({'error':str(e)},400)
        except Exception: self.send_json({'error':'Unexpected server error'},500)
if __name__=='__main__':
    host=os.getenv('HOST','127.0.0.1'); port=int(os.getenv('PORT','8000'));
    if host not in ('127.0.0.1','localhost','::1') and not PASSWORD: raise SystemExit('Set CINEVERSE_WORKSPACE_PASSWORD before binding non-loopback; use TLS reverse proxy')
    print(f'CineVerse local workspace: http://{host}:{port}',flush=True); ThreadingHTTPServer((host,port),Handler).serve_forever()
