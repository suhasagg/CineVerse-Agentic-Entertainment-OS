"""Wrestling: book fictional event, validate card, then choreograph dramatic cuts."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class WrestlingState(ProductionState):
    pass

def check_card(s):
    card = s['outputs']['booker']['card']
    good = len(card) >= 2 and all((isinstance(x, str) and x.strip() for x in card))
    return {'decisions': {'wrestling.card': 'valid' if good else 'rebook'}}

def route(s) -> Literal['choreograph', 'rebook']:
    return 'choreograph' if s['decisions']['wrestling.card'] == 'valid' else 'rebook'

def theatrical(s):
    return {'decisions': {'wrestling': 'fictional dramatic sequence; no real combat instruction'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(WrestlingState)
    g.add_node('book', rt.node('booker'))
    g.add_node('check_card', check_card)
    g.add_node('rebook', rt.node('booker', force_rules=True))
    g.add_node('choreograph', rt.node('choreographer'))
    g.add_node('theatrical', theatrical)
    g.add_edge(START, 'book')
    g.add_edge('book', 'check_card')
    g.add_conditional_edges('check_card', route, {'choreograph': 'choreograph', 'rebook': 'rebook'})
    g.add_edge('rebook', 'choreograph')
    g.add_edge('choreograph', 'theatrical')
    g.add_edge('theatrical', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('booker', s))
    apply(s, check_card(s))
    if route(s) == 'rebook':
        apply(s, rt.stage('booker', s, force_rules=True))
    apply(s, rt.stage('choreographer', s))
    apply(s, theatrical(s))
