"""Animation: world treatment, visual style branch, palette gate."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class AnimationState(ProductionState):
    pass

def style_route(s) -> Literal['handdrawn', 'dimensional']:
    return 'handdrawn' if 'hand-drawn' in s['brief'].get('style', '').lower() else 'dimensional'

def handdrawn(s):
    return {'decisions': {'animation.style': '2D layout and silhouette continuity'}}

def dimensional(s):
    return {'decisions': {'animation.style': '3D staging and coherent silhouettes'}}

def palette(s):
    return {'decisions': {'animation': 'palette reference: ' + s['outputs']['animation']['palette'][:160]}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(AnimationState)
    g.add_node('world', rt.node('animation'))
    g.add_node('handdrawn', handdrawn)
    g.add_node('dimensional', dimensional)
    g.add_node('palette', palette)
    g.add_edge(START, 'world')
    g.add_conditional_edges('world', style_route, {'handdrawn': 'handdrawn', 'dimensional': 'dimensional'})
    g.add_edge('handdrawn', 'palette')
    g.add_edge('dimensional', 'palette')
    g.add_edge('palette', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('animation', s))
    apply(s, handdrawn(s) if style_route(s) == 'handdrawn' else dimensional(s))
    apply(s, palette(s))
