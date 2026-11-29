"""Multi-step specialist boundaries. No specialist can invoke external side effects.

The same node functions run locally or as a native LangGraph subgraph. Runtime
context is explicitly projected from the parent; output validation is independent
of the model provider. Control-plane decisions are never delegated to an LLM.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, TypedDict
import json

JSON = dict[str, Any]
CONTROL = frozenset({'retrieval','rights','audience','rendering','evaluation','collaboration'})
MAX_OUTPUT_BYTES = 48_000
MAX_ATTEMPTS = 2

class SpecialistState(TypedDict, total=False):
    request: JSON
    baseline: JSON
    candidate: JSON
    result: JSON
    errors: list[str]
    attempt: int
    source: str

@dataclass(frozen=True)
class Contract:
    key: str
    name: str
    instruction: str
    permissions: tuple[str, ...]
    criteria: str


def _check(expected: Any, actual: Any, path: str = '$') -> list[str]:
    """Validate nested required fields and scalar types, including boolean/int distinction."""
    if type(expected) is not type(actual):
        return [f'{path}: expected {type(expected).__name__}']
    if isinstance(expected, dict):
        return [issue for k, v in expected.items() for issue in
                (_check(v, actual[k], f'{path}.{k}') if k in actual else [f'{path}.{k}: missing'])]
    if isinstance(expected, list) and expected:
        return [issue for i,v in enumerate(actual) for issue in _check(expected[0],v,f'{path}[{i}]')]
    return []


def project_context(contract: Contract, brief: JSON, prior: JSON, memory: list, review: JSON) -> JSON:
    perms = set(contract.permissions)
    safe = {k:brief[k] for k in ('title','story','mode','era','style','scenes','language','format','cast','selfRole','creativeNotes') if k in brief}
    if 'brief.read' not in perms:
        safe = {k:safe[k] for k in ('title','mode','scenes') if k in safe}
    if 'reference.read' in perms: safe['assets'] = list(brief.get('assets', []))
    allowed_prior = {k:prior[k] for k in ('casting','writer','cinematography','continuity','hollywood','game','animation','booker') if k in prior} if 'plan.read' in perms or contract.key in {'writer','cinematography'} else {}
    return {'brief':safe,'prior':allowed_prior,'memory':memory if 'memory.read' in perms else [],'review':review if 'plan.read' in perms else {}}

class Specialist:
    def __init__(self, contract: Contract, model: Callable | None, log: Callable):
        self.contract, self.model, self.log = contract, model, log

    def prepare(self, state: SpecialistState) -> SpecialistState:
        # Inputs are constructed by the supervisor, never by the model.
        return {'attempt':0,'errors':[],'source':'deterministic'}

    def generate(self, state: SpecialistState) -> SpecialistState:
        if self.model is None or self.contract.key in CONTROL:
            return {'candidate':state['baseline'],'source':'deterministic','errors':[]}
        attempt=state['attempt']+1
        try:
            candidate=self.model(self.contract.instruction+' Return JSON matching this example schema: '+json.dumps(state['baseline'])[:6000],{**state['request'],'validation_errors':state.get('errors',[])})
            return {'candidate':candidate,'attempt':attempt,'source':'model','errors':[]}
        except Exception as exc:
            # Log type only; provider exceptions can contain sensitive request content.
            return {'candidate':{},'attempt':attempt,'source':'model','errors':[f'provider failure: {type(exc).__name__}']}

    def validate(self,state:SpecialistState)->SpecialistState:
        errors=list(state.get('errors',[]));candidate=state.get('candidate',{})
        if not errors:
            try:
                if len(json.dumps(candidate,allow_nan=False).encode())>MAX_OUTPUT_BYTES: errors.append('output budget exceeded')
                else: errors.extend(_check(state['baseline'],candidate))
            except (ValueError,TypeError): errors.append('invalid JSON output')
        if self.contract.key=='cinematography' and not errors:
            if len(candidate['shots'])!=len(state['baseline']['shots']):errors.append('wrong shot count')
            elif any(not x['visual'].strip() or not x['title'].strip() for x in candidate['shots']):errors.append('empty shot')
        if self.contract.key=='editing' and not errors:
            if not set(candidate['sequence'])<=set(state['baseline']['sequence']):errors.append('unknown asset reference')
        return {'errors':errors}

    def route(self,state:SpecialistState)->str:
        if not state['errors']:return 'accept'
        if state['attempt']<MAX_ATTEMPTS and self.model is not None:return 'retry'
        return 'fallback'

    def accept(self,state:SpecialistState)->SpecialistState:
        # Strip top-level extra fields instead of passing model-invented commands downstream.
        return {'result':{k:state['candidate'][k] for k in state['baseline']}}

    def fallback(self,state:SpecialistState)->SpecialistState:
        self.log(self.contract.name,'fallback','Model output did not pass contract; using validated local plan')
        return {'result':state['baseline'],'source':'deterministic_fallback'}

    def compile(self):
        from langgraph.graph import StateGraph, START, END
        graph=StateGraph(SpecialistState)
        for name in ('prepare','generate','validate','accept','fallback'):graph.add_node(name,getattr(self,name))
        graph.add_edge(START,'prepare');graph.add_edge('prepare','generate');graph.add_edge('generate','validate')
        graph.add_conditional_edges('validate',self.route,{'accept':'accept','retry':'generate','fallback':'fallback'})
        graph.add_edge('accept',END);graph.add_edge('fallback',END)
        return graph.compile()

    def invoke_local(self,state:SpecialistState)->SpecialistState:
        state={**state,**self.prepare(state)}
        while True:
            state.update(self.generate(state));state.update(self.validate(state));route=self.route(state)
            if route!='retry':return {**state,**getattr(self,route)(state)}
