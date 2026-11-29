"""Render contract only. Provider submission remains an explicit server action."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class RenderState(ProductionState):
    pass

def route(s) -> Literal['hold', 'contract']:
    return 'hold' if s['outputs']['rights']['hold'] or not s['review']['pass'] or s.get('approval', {}).get('status') == 'rejected' else 'contract'

def hold(s):
    return {'outputs': {'rendering': {'status': 'blocked by policy or evaluation'}}, 'decisions': {'rendering': 'blocked'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(RenderState)
    g.add_node('policy', lambda s: {'decisions': {'render_policy': route(s)}})
    g.add_node('hold', hold)
    g.add_node('contract', rt.node('rendering', force_rules=True))
    g.add_edge(START, 'policy')
    g.add_conditional_edges('policy', route, {'hold': 'hold', 'contract': 'contract'})
    g.add_edge('hold', END)
    g.add_edge('contract', END)
    return g.compile()

def local(rt, s):
    apply(s, hold(s) if route(s) == 'hold' else rt.stage('rendering', s, force_rules=True))
