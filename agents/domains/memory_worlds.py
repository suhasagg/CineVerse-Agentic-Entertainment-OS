"""Memory reconstruction: private recollection treatment and source-aware branch."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class MemoryWorldState(ProductionState):
    pass

def source_route(s) -> Literal['reference', 'text_only']:
    return 'reference' if s['brief'].get('assets') else 'text_only'

def reference(s):
    return {'decisions': {'memory_worlds': 'selected source media; fictionalized reconstruction'}}

def text_only(s):
    return {'decisions': {'memory_worlds': 'text-only recollection; do not invent personal facts'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(MemoryWorldState)
    g.add_node('reconstruct', rt.node('memories'))
    g.add_node('reference', reference)
    g.add_node('text_only', text_only)
    g.add_edge(START, 'reconstruct')
    g.add_conditional_edges('reconstruct', source_route, {'reference': 'reference', 'text_only': 'text_only'})
    g.add_edge('reference', END)
    g.add_edge('text_only', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('memories', s))
    apply(s, reference(s) if source_route(s) == 'reference' else text_only(s))
