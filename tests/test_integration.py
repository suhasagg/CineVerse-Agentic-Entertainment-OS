import os,tempfile,unittest,subprocess,sys,time,socket,json,urllib.request,urllib.error
from pathlib import Path
from unittest.mock import patch
from agents.registry import SPECS,route_for
from agents.supervisor import run_graph
from memory.store import Memory,LAYERS
from integrations.youtube import upload
class IntegrationTests(unittest.TestCase):
 def test_specialist_registry(self):
  self.assertEqual(len(SPECS),23)
  for mode,required in [('Dream Wrestling','choreographer'),('Animation Universe','animation'),('GameVerse','game'),('Memory Worlds','memories'),('Star in Your Movie','avatar'),('Nostalgia Cinema','nostalgia')]:
   route=route_for(mode);self.assertIn(required,route);self.assertEqual(route[-3:],['evaluation','rights','rendering']);self.assertTrue(all(SPECS[k].permissions for k in route))
 def test_memory_exact_layers(self):
  self.assertEqual(LAYERS,('working','episodic','semantic','procedural','personalization','reflective'))
 def test_wrestling_workflow(self):
  with tempfile.TemporaryDirectory() as t,patch.dict(os.environ,{'LLM_API_KEY':'','LLM_MODEL':'','CINEVERSE_REQUIRE_LANGGRAPH':'0'}):
   m=Memory(Path(t)/'m.sqlite');p={'id':'b'*16,'mode':'Dream Wrestling','story':'Two original rivals compete for a fictional title','title':'Rivalry','scenes':3,'rights':False,'assets':[]};r=run_graph(p,lambda *args:None,m);self.assertIn('booker',r['specialists']);self.assertIn('choreographer',r['specialists']);self.assertNotIn('hollywood',r['specialists']);self.assertTrue(r['specialists']['rights']['hold']);self.assertEqual(len(r['shots']),3)
 def test_youtube_reject_before_oauth(self):
  with self.assertRaises(PermissionError):upload('missing.json','missing.mp4','Test','',approve=False,rights_attested=True)
 def test_social_approval_http(self):
  with tempfile.TemporaryDirectory() as td:
   with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
   proc=subprocess.Popen([sys.executable,'app.py'],env={**os.environ,'HOST':'127.0.0.1','PORT':str(port),'CINEVERSE_DATA':td,'CINEVERSE_WORKSPACE_PASSWORD':'','CINEVERSE_REQUIRE_LANGGRAPH':'0','LLM_API_KEY':'','LLM_MODEL':''},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   def req(path,data=None):
    with urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{port}'+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'}),timeout=4) as r:return json.load(r)
   try:
    for _ in range(50):
     try:req('/api/state');break
     except OSError:time.sleep(.1)
    p=req('/api/project',{'title':'Original story','story':'Two friends find an enchanted island','rights':True,'mode':'Animation Universe','scenes':2});pid=p['id']
    for _ in range(50):
     if next(x for x in req('/api/state')['projects'] if x['id']==pid)['status']=='planned':break
     time.sleep(.1)
    base={'id':pid,'platform':'WhatsApp','caption':'Join us','approve':True}
    with self.assertRaises(urllib.error.HTTPError):req('/api/social/prepare',base)
    req('/api/publish',{'id':pid,'confirmDistribution':True});room=req('/api/room',{'id':pid})
    with self.assertRaises(urllib.error.HTTPError):req('/api/social/prepare',{**base,'approve':False})
    with self.assertRaises(urllib.error.HTTPError):req('/api/social/prepare',{**base,'room':'invalid'})
    r=req('/api/social/prepare',{**base,'room':room['id']});self.assertEqual(r['room'],room['id']);self.assertIn('no post sent',r['status'])
   finally:proc.terminate();proc.wait(timeout=5)
if __name__=='__main__':unittest.main()
