"""Authorised attachment retrieval and role assignment."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class RetrievalState(ProductionState):
    pass

def asset_route(s) -> Literal['reference_cast', 'original_cast']:
    return 'reference_cast' if s['outputs']['retrieval']['asset_ids'] else 'original_cast'

def flag(s):
    return {'decisions': {'retrieval': 'project-selected references only'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(RetrievalState)
    g.add_node('retrieve', rt.node('retrieval', force_rules=True))
    g.add_node('reference_cast', rt.node('casting'))
    g.add_node('original_cast', rt.node('casting', instruction='Use original fictional cast; no reference images attached.'))
    g.add_node('scope', flag)
    g.add_edge(START, 'retrieve')
    g.add_conditional_edges('retrieve', asset_route, {'reference_cast': 'reference_cast', 'original_cast': 'original_cast'})
    g.add_edge('reference_cast', 'scope')
    g.add_edge('original_cast', 'scope')
    g.add_edge('scope', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('retrieval', s, force_rules=True))
    apply(s, rt.stage('casting', s, instruction=None if asset_route(s) == 'reference_cast' else 'Use original fictional cast; no reference images attached.'))
    apply(s, flag(s))
