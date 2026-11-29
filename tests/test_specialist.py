import unittest
from unittest.mock import Mock
from agents.specialist import Contract, Specialist, project_context
from agents.registry import route_for

class SpecialistTests(unittest.TestCase):
    def contract(self,key='cinematography',permissions=('brief.read','plan.read')):
        return Contract(key,'Test specialist','Produce output.',permissions,'valid')
    def baseline(self):return {'shots':[{'title':'Opening','visual':'Scene','camera':'Wide','dialogue':'','sound':'Music'}]}
    def test_invalid_nested_output_retries_then_falls_back(self):
        model=Mock(return_value={'shots':[{'title':'Opening','visual':42}]})
        r=Specialist(self.contract(),model,Mock()).invoke_local({'baseline':self.baseline(),'request':{}})
        self.assertEqual(model.call_count,2);self.assertEqual(r['source'],'deterministic_fallback');self.assertEqual(r['result'],self.baseline())
    def test_model_repair_receives_errors(self):
        model=Mock(side_effect=[{'shots':[]},self.baseline()]);r=Specialist(self.contract(),model,Mock()).invoke_local({'baseline':self.baseline(),'request':{}})
        self.assertEqual(r['attempt'],2);self.assertIn('wrong shot count',model.call_args.args[1]['validation_errors']);self.assertEqual(r['source'],'model')
    def test_permission_projection(self):
        c=self.contract('music',('plan.read',));r=project_context(c,{'title':'t','mode':'m','scenes':2,'story':'private','assets':['secret'],'consent':True},{'casting':{'world':'w'},'rights':{'hold':False}},[{'private':'memory'}],{})
        self.assertNotIn('story',r['brief']);self.assertNotIn('assets',r['brief']);self.assertNotIn('consent',r['brief']);self.assertEqual(r['memory'],[]);self.assertNotIn('rights',r['prior'])
    def test_control_plane_never_calls_model(self):
        model=Mock();r=Specialist(self.contract('rights'),model,Mock()).invoke_local({'baseline':{'hold':'Required'},'request':{}});model.assert_not_called();self.assertEqual(r['result']['hold'],'Required')
    def test_asset_injection_rejected(self):
        model=Mock(return_value={'sequence':['unauthorized'],'transition':'Cut'});r=Specialist(self.contract('editing'),model,Mock()).invoke_local({'baseline':{'sequence':['allowed'],'transition':'Cut'},'request':{}});self.assertEqual(r['result']['sequence'],['allowed'])
    def test_routes(self):
        for mode,agents in [('Creature Adventures',{'animation','game'}),('Fantasy Worlds',{'animation','hollywood'}),('Arcade Quest',{'game'}),('Tournament Lab',{'booker','choreographer'}),('Episode Studio',{'nostalgia','hollywood'}),('Trailer Studio',{'hollywood'})]:
            self.assertTrue(agents<=set(route_for(mode)));self.assertEqual(route_for(mode)[-2:],['rights','rendering'])
    def test_native_specialist_when_installed(self):
        from agents.supervisor import NATIVE
        if not NATIVE:self.skipTest('LangGraph unavailable')
        result=Specialist(self.contract(),None,Mock()).compile().invoke({'request':{},'baseline':self.baseline()});self.assertEqual(result['result'],self.baseline())
