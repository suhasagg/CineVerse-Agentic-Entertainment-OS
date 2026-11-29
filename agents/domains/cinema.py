"""Hollywood: directing, pacing, alternative treatment, locked narrative."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class CinemaState(ProductionState):
    pass

def pace(state):
    beats = state['outputs']['hollywood']['beats']
    good = len(beats) >= 3 and all((isinstance(x, str) and x.strip() for x in beats))
    return {'decisions': {'cinema.pacing': 'accepted' if good else 'repair'}}

def route(state) -> Literal['lock', 'rewrite']:
    return 'lock' if state['decisions']['cinema.pacing'] == 'accepted' else 'rewrite'

def lock(state):
    return {'decisions': {'cinema': 'story treatment locked'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(CinemaState)
    g.add_node('direct', rt.node('hollywood'))
    g.add_node('pacing', pace)
    g.add_node('rewrite', rt.node('hollywood', force_rules=True))
    g.add_node('lock', lock)
    g.add_edge(START, 'direct')
    g.add_edge('direct', 'pacing')
    g.add_conditional_edges('pacing', route, {'lock': 'lock', 'rewrite': 'rewrite'})
    g.add_edge('rewrite', 'lock')
    g.add_edge('lock', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('hollywood', s))
    apply(s, pace(s))
    if route(s) == 'rewrite':
        apply(s, rt.stage('hollywood', s, force_rules=True))
    apply(s, lock(s))
