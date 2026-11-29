"""Game cinema: establish level objective, select POV or third-person camera grammar."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class GameState(ProductionState):
    pass

def view(s) -> Literal['pov', 'third_person']:
    return 'pov' if 'pov' in s['brief'].get('format', '').lower() else 'third_person'

def pov(s):
    return {'decisions': {'game.camera': 'First-person concept; no actual interactive gameplay'}}

def third(s):
    return {'decisions': {'game.camera': 'Third-person cinematic coverage'}}

def objective(s):
    return {'decisions': {'gaming': 'level objective and reward continuity'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(GameState)
    g.add_node('level', rt.node('game'))
    g.add_node('pov', pov)
    g.add_node('third_person', third)
    g.add_node('objective', objective)
    g.add_edge(START, 'level')
    g.add_conditional_edges('level', view, {'pov': 'pov', 'third_person': 'third_person'})
    g.add_edge('pov', 'objective')
    g.add_edge('third_person', 'objective')
    g.add_edge('objective', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('game', s))
    apply(s, pov(s) if view(s) == 'pov' else third(s))
    apply(s, objective(s))
