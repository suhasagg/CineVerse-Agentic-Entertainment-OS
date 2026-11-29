"""Distribution preparation and spatial viewing; no posting by an agent."""
from typing import Literal
from agents.creative import rights
from ..state import ProductionState
from ..runtime import apply

class DistributionState(ProductionState):
    pass

def sharing_route(s) -> Literal['private_draft', 'composer']:
    return 'private_draft' if rights(s['brief']) else 'composer'

def private(s):
    return {'decisions': {'social': 'private drafts; rights hold'}}

def composer(s):
    return {'decisions': {'social': 'composer preparation only; explicit sharing approval still required'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(DistributionState)
    g.add_node('spatial', rt.node('spatial'))
    g.add_node('captions', rt.node('social'))
    g.add_node('private_draft', private)
    g.add_node('composer', composer)
    g.add_edge(START, 'spatial')
    g.add_edge('spatial', 'captions')
    g.add_conditional_edges('captions', sharing_route, {'private_draft': 'private_draft', 'composer': 'composer'})
    g.add_edge('private_draft', END)
    g.add_edge('composer', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('spatial', s))
    apply(s, rt.stage('social', s))
    apply(s, private(s) if sharing_route(s) == 'private_draft' else composer(s))
