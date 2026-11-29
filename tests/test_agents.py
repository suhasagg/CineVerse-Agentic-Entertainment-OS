import unittest
from unittest.mock import patch
from agents.creative import llm, rights

class ProviderBoundaryTests(unittest.TestCase):
    def test_rights(self):
        self.assertIsNotNone(rights({'rights':False}))
        self.assertIsNotNone(rights({'rights':True,'likeness':True,'consent':False}))
        self.assertIsNone(rights({'rights':True,'likeness':True,'consent':True}))
    def test_provider_disabled_without_key(self):
        with patch.dict('os.environ', {'LLM_API_KEY':'','LLM_MODEL':''}):
            self.assertIsNone(llm('test',{}))
    def test_provider_rejects_non_object(self):
        with patch.dict('os.environ',{'LLM_API_KEY':'test','LLM_MODEL':'test','LLM_PROVIDER':'openai-compatible'}), patch('agents.creative.request',return_value={'choices':[{'message':{'content':'[]'}}]}):
            with self.assertRaises(ValueError):llm('test',{})
