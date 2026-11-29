import tempfile, unittest, os
from pathlib import Path
from unittest.mock import patch
from memory.store import Memory,LAYERS
from agents.supervisor import run_graph,NATIVE

class GraphMemory(unittest.TestCase):
    def test_layers_and_isolation(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'memory.sqlite'; m=Memory(p); a='a'*16;b='b'*16
            for l in LAYERS:m.put(a,l,'test',{'value':l},'test')
            self.assertEqual(len(Memory(p).get(a)),6);self.assertEqual(m.get(b),[])
            self.assertEqual(m.forget(a,'personalization'),1);self.assertEqual(m.get(a,'personalization'),[])
            self.assertLessEqual(len(m.context(a,100)),5)
    def test_graph(self):
        with tempfile.TemporaryDirectory() as td,patch.dict(os.environ,{'LLM_API_KEY':'','LLM_MODEL':'','CINEVERSE_REQUIRE_LANGGRAPH':'0'}):
            m=Memory(Path(td)/'memory.sqlite');p={'id':'c'*16,'story':'A fictional hero travels to an island','title':'Island','mode':'Hollywood Studio','cast':'Original cast','era':'Contemporary','scenes':3,'rights':False,'assets':[],'revision':1}
            logs=[];result=run_graph(p,lambda *x:logs.append(x),m)
            self.assertEqual(len(result['shots']),3);self.assertTrue(result['review']['pass']);self.assertEqual(set(x['layer'] for x in m.get(p['id'])),set(LAYERS));self.assertTrue(any(x[1]=='hold' for x in logs));self.assertIn('Native LangGraph' if NATIVE else 'Compatibility' if False else 'Offline compatibility',result['engine'])
    def test_required_runtime(self):
        if NATIVE:self.skipTest('Native dependency installed')
        with tempfile.TemporaryDirectory() as td,patch.dict(os.environ,{'CINEVERSE_REQUIRE_LANGGRAPH':'1'}):
            with self.assertRaises(RuntimeError):run_graph({'id':'a'*16,'scenes':2},lambda *x:None,Memory(Path(td)/'m.sqlite'))
if __name__=='__main__':unittest.main()
