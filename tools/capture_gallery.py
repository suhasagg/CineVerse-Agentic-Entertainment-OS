"""Browser gallery on disposable workspace using selected Drive references and original test assets. Offline snapshot UI capture; not public sharing."""
import os,time,json,urllib.request,urllib.parse,tempfile,subprocess,sys,socket,base64
from pathlib import Path
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'docs/screenshots';out.mkdir(parents=True,exist_ok=True)
SAMPLES=[('Hollywood Studio','The Atlas Protocol','A rescue pilot and codebreaker unlock a hidden city.','Rescue pilot','Contemporary','Cinematic live action'),('Dream Wrestling','Clash of Titans','Two original wrestling champions face a dramatic arena rivalry.','Ringside announcer','Contemporary','Cinematic live action'),('Animation Universe','Lantern Kingdom','An inventor and talking fox restore light to a magical kingdom.','Inventor','Contemporary','3D animation'),('Nostalgia Cinema','Midnight on Sunset','A classic-era detective follows a mystery through neon streets.','Detective','1980s nostalgia','Cinematic live action'),('GameVerse','Velocity Rift','An original speedster races a rival through digital portals.','Player avatar','Futuristic','Game cinematics'),('Star in Your Movie','Beyond the Horizon','A traveler joins fictional explorers to rescue a remote colony.','Lead explorer','Futuristic','Cinematic live action'),('Memory Worlds','Summer of Tomorrow','A fictional childhood vacation becomes an enchanted seaside journey.','Narrator','1990s nostalgia','Hand-drawn animation'),('Crossover Worlds','Seven Gates','Original heroes repair a fractured multiverse.','Portal guardian','Futuristic','3D animation'),('Alternate Endings','Second Choice','A scientist chooses a different path and discovers a hopeful ending.','Scientist','Contemporary','Cinematic live action'),('Fantasy Sports','Final at Aurora','Two fictional teams face a final under northern lights.','Team captain','Contemporary','Cinematic live action'),('Custom Video Studio','Postcards from Aurora','Compose an original travel montage using landscape references.','Travel narrator','Contemporary','Documentary'),('Fan-to-Film','City Above Clouds','A fan pitches an original floating-city adventure.','Co-writer','Futuristic','3D animation')]
with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
base=f'http://127.0.0.1:{port}'
def req(path,d=None,raw=None,mime='application/json'):
 data=raw if raw is not None else json.dumps(d).encode() if d is not None else None
 with urllib.request.urlopen(urllib.request.Request(base+path,data=data,headers={'Content-Type':mime}),timeout=15) as r:return json.load(r)
def wait(pid,expected='planned'):
 for _ in range(250):
  p=next(p for p in req('/api/state')['projects'] if p['id']==pid)
  if p['status']==expected:return p
  if p['status']=='failed':raise RuntimeError(p['logs'])
  time.sleep(.1)
 raise RuntimeError('timeout')
with tempfile.TemporaryDirectory() as td:
 env={**os.environ,'CINEVERSE_DATA':td,'PORT':str(port),'HOST':'127.0.0.1','CINEVERSE_WORKSPACE_PASSWORD':'','LLM_API_KEY':'','LLM_MODEL':'','RUNWAY_API_KEY':''}
 server=subprocess.Popen([sys.executable,str(ROOT/'app.py')],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  for _ in range(50):
   try:req('/api/state');break
   except Exception:time.sleep(.1)
  assets=[]
  for i,(name,colors) in enumerate([('Aurora ridge.png',((30,31,70),(224,174,58))),('Neon horizon.png',((21,24,56),(84,173,187))),('Portal study.png',((47,22,64),(221,170,105))),('Original avatar.png',((38,33,67),(66,165,82)))]):
   im=Image.new('RGB',(960,540));draw=ImageDraw.Draw(im);a,b=colors
   for y in range(540):
    t=y/540;draw.line((0,y,960,y),fill=tuple(int(a[j]*(1-t)+b[j]*t) for j in range(3)))
   draw.ellipse((620,65,760,205),fill=(238,204,169));draw.polygon([(0,480),(185,240),(360,420),(510,280),(750,440),(960,260),(960,540),(0,540)],fill=(37,35,65));draw.polygon([(0,520),(140,430),(390,505),(580,400),(960,480),(960,540),(0,540)],fill=(15,19,35))
   if i==3:draw.ellipse((410,165,550,305),fill=(238,204,169));draw.rounded_rectangle((355,295,605,505),55,fill=(29,128,56))
   f=Path(td)/name;im.save(f);a=req('/api/upload?name='+urllib.parse.quote(name),raw=f.read_bytes(),mime='image/png');assets.append(a['id']);req('/api/asset/edit',{'id':a['id'],'role':'Original character concept' if i==3 else 'Location','note':'Original sample illustration.','name':'Gallery producer'})
  ids=[]
  catalog=req('/api/state')['assets']; hollywood=[a['id'] for a in catalog if a.get('collection')=='Hollywood & game references']; wrestling=[a['id'] for a in catalog if a.get('collection')=='Wrestling'];
  for mode,title,story,role,era,style in SAMPLES:
   preferred=req('/api/state').get('coverMap',{}).get(mode,[]);chosen=preferred+[a['id'] for a in catalog if mode in a.get('featureModes',[]) and a['id'] not in preferred]; selected_refs=(chosen[:3]+assets)[:4];
   p=req('/api/project',{'mode':mode,'title':title,'story':story,'cast':'Original fictional cast','selfRole':role,'creativeNotes':'Original sample production.','era':era,'style':style,'scenes':3,'rights':True,'assets':selected_refs});pid=p['id'];ids.append(pid);p=wait(pid)
   req('/api/cast',{'id':pid,'revision':p['revision'],'asset':selected_refs[-1],'role':role,'identity':'Original character'});p=wait(pid)
   req('/api/timeline',{'id':pid,'revision':p['revision'],'items':[{'asset':a,'start':0,'duration':2} for a in selected_refs[:3]]});p=wait(pid)
   req('/api/review',{'id':pid,'revision':p['revision'],'name':'Gallery producer','decision':'Approved','note':'Sample storyboard ready for review.'});req('/api/comment',{'id':pid,'name':'Gallery editor','text':'Try a wide shot before the reveal.'});req('/api/publish',{'id':pid,'confirmDistribution':True});req('/api/vote',{'id':pid})
  req('/api/montage',{'id':ids[10],'confirmCost':True});wait(ids[10],'rendered');req('/api/publish',{'id':ids[10],'confirmDistribution':True})
  room=req('/api/room',{'id':ids[10]});req('/api/room/chat',{'room':room['id'],'name':'Gallery editor','text':'Ready for the premiere!'})
  room2=req('/api/room',{'id':ids[0]});req('/api/room/chat',{'room':room2['id'],'name':'Gallery producer','text':'Let us review the opening together.'})
  try:req('/api/review',{'id':ids[0],'revision':1,'decision':'Approved'});raise AssertionError('Expected conflict')
  except urllib.error.HTTPError as e:assert e.code==409
  blocked=req('/api/project',{'title':'Rights pending','story':'Private planning only','mode':'Hollywood Studio','rights':False,'scenes':2});wait(blocked['id'])
  try:req('/api/publish',{'id':blocked['id'],'confirmDistribution':True});raise AssertionError('Expected rights hold')
  except urllib.error.HTTPError as e:assert e.code==400
  # Real API states for the new approval gallery; no provider render or publish request is sent.
  approval_ids=[]
  for decision,title in [(None,'Pending premiere approval'),(True,'Approved director cut'),(False,'Rejected director cut')]:
   a=req('/api/project',{'title':title,'story':'A fictional explorer visits a floating island.','mode':'Animation Universe','style':'Hand-drawn animation','scenes':3,'rights':True,'requireApproval':True,'assets':req('/api/state')['coverMap']['Animation Universe'][:3]});a=wait(a['id']);assert a['plan']['approval']['status']=='pending'
   try:req('/api/publish',{'id':a['id'],'confirmDistribution':True});raise AssertionError('Expected approval gate')
   except urllib.error.HTTPError as e:assert e.code==400
   if decision is not None:
    a=req('/api/approval',{'id':a['id'],'revision':a['revision'],'approved':decision});assert a['plan']['approval']['status']==('approved' if decision else 'rejected')
   approval_ids.append(a['id'])
  manifest=[]
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);page=browser.new_page(viewport={'width':1440,'height':950},device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));snapshot=req('/api/state')
   # Render a self-contained document, without navigating to a server in the managed browser.
   # API state is a captured local server response; this is an offline UI gallery, not live E2E.
   for a in snapshot['assets']:
    with urllib.request.urlopen(base+a['url']) as r: a['url']='data:'+a['mime']+';base64,'+base64.b64encode(r.read()).decode()
   for p in snapshot['projects']:
    if p.get('video'):
     with urllib.request.urlopen(base+p['video']) as r:p['video']='data:video/mp4;base64,'+base64.b64encode(r.read()).decode()
   html=(ROOT/'static/index.html').read_text();html=html.replace('<link href="/style.css" rel="stylesheet">','').replace('<link rel="stylesheet" href="/style.css">','').replace('<link rel="stylesheet" href="/studio.css">','')
   import re
   html=re.sub(r'<link[^>]*href="/(?:style|studio|experiences|orchestration)\.css"[^>]*>','',html)
   html=html.replace('</head>','<style>'+ (ROOT/'static/style.css').read_text()+(ROOT/'static/studio.css').read_text()+(ROOT/'static/experiences.css').read_text()+(ROOT/'static/orchestration.css').read_text()+'</style></head>')
   shim='window.CINEVERSE_CAPTURE_ORIGIN="https://cineverse.example";window.fetch=async (path)=>({ok:true,json:async()=>('+json.dumps(snapshot).replace('</','<\\/')+')});'
   html=html.replace('<script src="/app.js"></script>','<script>'+shim+(ROOT/'static/app.js').read_text()+'</script>').replace('<script src="/studio.js"></script>','<script>'+(ROOT/'static/studio.js').read_text()+'</script>')
   html=html.replace('<script src="/upgrade.js"></script>','<script>'+(ROOT/'static/upgrade.js').read_text()+'</script>');html=html.replace('<script src="/experiences.js"></script>','<script>'+(ROOT/'static/experiences.js').read_text()+'</script>');html=html.replace('<script src="/orchestration.js"></script>','<script>'+(ROOT/'static/orchestration.js').read_text()+'</script>');page.set_content(html,wait_until='domcontentloaded');page.wait_for_function('state.projects.length >= 12')
   def shot(name,description,selector=None):
    if selector:page.locator(selector).first.scroll_into_view_if_needed();page.evaluate('(s)=>window.scrollBy(0,document.querySelector(s).getBoundingClientRect().top-85)',selector)
    else:page.evaluate('window.scrollTo(0,0)')
    page.wait_for_timeout(70);fn=f'{len(manifest)+1:02d}-{name}.jpg';page.screenshot(path=str(out/fn),type='jpeg',quality=82,animations='disabled');manifest.append({'file':fn,'description':description});print(fn,flush=True)
   shot('discover','Discover landing and workspace metrics');shot('universes','Twelve entertainment universes','#universes');shot('community','Published sample productions','#feed')
   for i,(mode,title,story,role,era,style) in enumerate(SAMPLES):
    page.evaluate('(m)=>{openTab("create");$("mode").value=m}',mode)
    for key,value in [('title',title),('story',story),('cast','Original fictional cast'),('selfRole',role),('creativeNotes','Original sample storyboard; collaborate with friends.')]:page.locator(f'[name={key}]').fill(value)
    page.locator('[name=era]').select_option(era);page.locator('[name=style]').select_option(style);page.locator('[name=rights]').check();shot(f'brief-{i+1:02d}',f'Creation brief: {mode}')
   page.evaluate('openTab("library")');shot('media-import','Google Photos sources and media import');shot('media-annotations','Custom assets and collaborative annotations','#assets')
   page.evaluate('openTab("projects")');shot('production-library','Production library with sample projects')
   def project(pid,pane='overview'):page.evaluate('([id,pane])=>{selected=id;detailSig="";openTab("projects");workPane=pane;renderWorkspace(true)}',[pid,pane])
   for i,pid in enumerate(ids):project(pid);shot(f'production-{i+1:02d}',f'Production control and agent trace: {SAMPLES[i][1]}','#detail')
   for pane,num in [('casting',5),('timeline',3),('review',3),('distribution',2)]:
    indexes=[0,4,10] if pane=='timeline' else list(range(num))
    for i in indexes:project(ids[i],pane);shot(f'{pane}-{i+1:02d}',f'{pane.title()} workspace: {SAMPLES[i][1]}','#workspaceNav')
   page.evaluate('openTab("rooms")');shot('rooms','Watch-party directory');page.evaluate('(id)=>{roomId=id;updateRoom()}',room['id']);shot('watch-montage','Shared local montage and party chat','#roomDetail');page.evaluate('(id)=>{roomId=id;updateRoom()}',room2['id']);shot('watch-storyboard','Shared storyboard and group review','#roomDetail')
   page.evaluate('openTab("immersive")');shot('immersive','Fullscreen and WebXR theatre settings');page.evaluate('$("vrPlayer").innerHTML=`<video class="player" controls src="${$("vrSelect").value}"></video>`');shot('cinema-player','Rendered local montage in cinema player')
   page.evaluate('openTab("governance")');shot('governance','Integration status and audit trail');project(blocked['id']);shot('rights-hold','Private production held by rights gate','#detail')
   page.set_viewport_size({'width':390,'height':844});page.evaluate('openTab("home")');shot('mobile-discover','Responsive mobile discovery');page.evaluate('openTab("create")');shot('mobile-create','Responsive mobile creation');page.set_viewport_size({'width':1440,'height':950});project(ids[0]);shot('agent-memory','Six-layer persistent memory controls','#memoryPanel');project(ids[0],'distribution');shot('social-integrations','Platform-specific social sharing and approval','#socialPanel');page.locator('#socialPanel [data-choose-platform=Facebook]').click();page.locator('#socialPanel .shareApproval').check();shot('share-facebook','Facebook composer preparation with explicit approval','#socialPanel');page.locator('#socialPanel [data-choose-platform=YouTube]').click();shot('share-youtube','YouTube Studio publication preparation','#socialPanel');page.evaluate('openTab("rooms")');page.evaluate('(id)=>{roomId=id;updateRoom()}',room['id']);shot('watch-party-sharing','Media-rich watch party with invitation, chat and social destinations','#partyShare');page.locator('#partyShare [data-choose-platform=WhatsApp]').click();page.locator('#partyShare .shareApproval').check();shot('watch-party-whatsapp','WhatsApp watch-party invitation ready for approval','#partyShare')
   page.evaluate('openTab("experiences")');shot('adventure-lab','Adventure Lab: eight creative experiences');shot('adventure-catalog','Additional experience cards','.labGrid article:nth-child(5)')
   for key in ['creatures','fantasy','arcade','tournament','branches','episodes','trailers','memory']:
    page.evaluate('(id)=>chooseAdventure(id)',key);shot('lab-'+key,'Adventure Lab: '+key+' with curated media and selectable storyline')
   page.evaluate('chooseAdventure("arcade")');page.locator('[data-lab-choice="2"]').click();shot('arcade-selected','Arcade quest alternate storyline and selected references');page.locator('[data-lab-build]').click();shot('lab-to-create','Adventure brief transferred to the production creation studio');page.set_viewport_size({'width':390,'height':844});page.evaluate('openTab("experiences");chooseAdventure(null)');shot('mobile-adventures','Responsive Adventure Lab on mobile');page.set_viewport_size({'width':1440,'height':950});page.evaluate('openTab("orchestration")');shot('agent-studio','Domain graph explorer and artwork')
   for key in ['cinema','wrestling','animation','gaming','nostalgia','avatar','memory_worlds','retrieval','production','collaboration','evaluation','social','rendering']:
    page.evaluate('(key)=>selectDomain(key)',key);shot('graph-'+key,'Domain conditional graph: '+key,'#graphDetail')
   for i,title in enumerate(['pending','approved','rejected']):
    page.evaluate('(id)=>{graphProject=id;renderGraphStudio()}',approval_ids[i]);shot('approval-'+title,'Checkpoint approval: '+title,'#graphCheckpointApproval')
   page.evaluate('openTab("rooms")');page.evaluate('(id)=>{roomId=id;updateRoom()}',room['id']);page.locator('#partyShare [data-choose-platform=Telegram]').click();shot('watch-party-telegram','Telegram watch-party invitation preview','#partyShare');page.evaluate('openTab("orchestration")');page.set_viewport_size({'width':390,'height':844});page.evaluate('selectDomain("gaming")');shot('mobile-agent-studio','Responsive orchestration explorer');page.set_viewport_size({'width':1440,'height':950});page.evaluate('openTab("library")');shot('reference-collections','Curated theme boards and selectable reference artwork','#referenceBoard')
   for theme in ['Hollywood Studio','Nostalgia Cinema','GameVerse','Fantasy Worlds','Creature Adventures','Dream Wrestling','Star in Your Movie','Memory Worlds','Arcade Quest','Crossover Worlds','Fantasy Sports','Custom Video Studio']:
    page.evaluate('(m)=>selectReferenceTheme(m)',theme);shot('reference-'+theme.lower().replace(' ','-'),'Curated reference board: '+theme,'#referenceBoard')
   page.evaluate('selectReferenceTheme("Hollywood Studio")');page.locator('[data-reference-pick]').nth(1).click();shot('reference-selected','Selected adventure reference ready for creative brief','#referenceBoard');page.locator('[data-reference-create]').click();shot('reference-to-brief','Theme and chosen reference carried into creation studio')
   project(ids[0],'distribution');
   for platform in ['X','Instagram','Discord','Reddit','LinkedIn']:
    page.locator(f'#socialPanel [data-choose-platform={platform}]').click();shot('share-'+platform.lower(),platform+' distribution composer preparation','#socialPanel')
   page.evaluate('openTab("library");selectReferenceTheme("Creature Adventures")');page.set_viewport_size({'width':390,'height':844});shot('mobile-reference-boards','Responsive themed reference board','#referenceBoard');browser.close()
   assert not errors,errors
  (out/'manifest.json').write_text(json.dumps(manifest,indent=2));print('CAPTURED',len(manifest),'browser errors',errors,flush=True)
 finally:server.terminate();server.wait(timeout=5)
