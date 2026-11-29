"""Test actual unified domain entrypoint."""
import os,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from agents.supervisor import run_graph,resume_graph,NATIVE
from memory.store import Memory
from agents.runtime import Runtime,apply
from agents.domains import evaluation,production,wrestling
from agents.supervisor import build,saver,config

class DomainGraphs(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.env=patch.dict(os.environ,{'LLM_API_KEY':'','LLM_MODEL':'','CINEVERSE_REQUIRE_LANGGRAPH':'0'});self.env.start();self.addCleanup(self.env.stop)
        self.memory=Memory(Path(self.temp.name)/'memory.sqlite');self.log=lambda *a:None
    def brief(self,mode='Hollywood Studio',**kwargs):
        return {'id':'a'*16,'title':'Original story','mode':mode,'story':'Two fictional explorers find an island','scenes':3,'rights':True,'assets':[],'revision':1,'style':'3D animation',**kwargs}
    def test_domains_distinct_and_mode_routing(self):
        for idx,(mode,domain,keys) in enumerate([('Hollywood Studio','cinema',{'hollywood'}),('Dream Wrestling','wrestling',{'booker','choreographer'}),('Animation Universe','animation',{'animation'}),('GameVerse','gaming',{'game'}),('Nostalgia Cinema','nostalgia',{'nostalgia','hollywood'}),('Star in Your Movie','avatar',{'avatar','hollywood'}),('Memory Worlds','memory_worlds',{'memories','nostalgia'})]):
            r=run_graph(self.brief(mode,id=f'{idx:016x}'),self.log,self.memory);self.assertIn(domain,r['domains']);self.assertTrue(keys<=set(r['specialists']));self.assertTrue(r['review']['pass']);self.assertEqual(len(r['shots']),3)
    def test_animation_and_gaming_branch_decisions(self):
        a=run_graph(self.brief('Animation Universe',style='Hand-drawn animation'),self.log,self.memory);self.assertIn('2D',a['decisions']['animation.style'])
        b=run_graph(self.brief('GameVerse',format='Game POV concept',id='b'*16),self.log,self.memory);self.assertIn('First-person',b['decisions']['game.camera'])
    def test_checkpoint_approve_and_reject(self):
        for i,approved in enumerate([True,False]):
            p=self.brief(id=f'{i+20:016x}',requireApproval=True);p['plan']=run_graph(p,self.log,self.memory);self.assertEqual(p['plan']['approval']['status'],'pending')
            result=resume_graph(p,approved,self.log,self.memory);self.assertEqual(result['approval']['status'],'approved' if approved else 'rejected')
            if not approved:self.assertIn('blocked',result['specialists']['rendering']['status'])
    def test_stale_revision_and_rights_hold(self):
        p=self.brief(requireApproval=True);p['plan']=run_graph(p,self.log,self.memory);p['revision']=2
        with self.assertRaises(ValueError):resume_graph(p,True,self.log,self.memory)
        p=self.brief(id='b'*16,rights=False,requireApproval=True);r=run_graph(p,self.log,self.memory);self.assertEqual(r['approval']['status'],'held');self.assertIn('blocked',r['specialists']['rendering']['status'])
    def test_bounded_repair(self):
        p=self.brief();rt=Runtime(self.memory,self.log);s={'brief':p,'outputs':{'cinematography':{'shots':[]},'continuity':{'issues':['inconsistent']}},'specialist_trace':{},'decisions':{},'repairs':0,'review':{},'context':[]};evaluation.local(rt,s);self.assertTrue(s['review']['pass']);self.assertEqual(s['repairs'],1)
    def test_native_children_and_send_join(self):
        if not NATIVE:self.skipTest('Native LangGraph unavailable')
        p=self.brief('GameVerse');rt=Runtime(self.memory,self.log)
        with saver(self.memory) as cp:
            graph=build(rt,cp);names={name for name,subgraph in graph.get_subgraphs()};self.assertTrue({'cinema','gaming','craft','quality'}<=names)
            out=graph.invoke({'brief':p,'outputs':{},'specialist_trace':{},'decisions':{}},config(p));self.assertTrue({'voice','music','cinematography','continuity','editing'}<=set(out['outputs']))
