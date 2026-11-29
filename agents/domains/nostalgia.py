"""Era-specific production design; real younger likeness remains gated by consent."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class NostalgiaState(ProductionState):
    pass

def consent_route(s) -> Literal['period', 'restricted']:
    p = s['brief']
    return 'restricted' if ('younger' in p.get('era', '').lower() or p.get('likeness')) and (not (p.get('rights') and p.get('consent'))) else 'period'

def period(s):
    return {'decisions': {'nostalgia': 'era-specific wardrobe and environment; rights gate still applies'}}

def restricted(s):
    return {'decisions': {'nostalgia': 'original period character only; likeness approval missing'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(NostalgiaState)
    g.add_node('era_design', rt.node('nostalgia'))
    g.add_node('period', period)
    g.add_node('restricted', restricted)
    g.add_edge(START, 'era_design')
    g.add_conditional_edges('era_design', consent_route, {'period': 'period', 'restricted': 'restricted'})
    g.add_edge('period', END)
    g.add_edge('restricted', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('nostalgia', s))
    apply(s, period(s) if consent_route(s) == 'period' else restricted(s))
