"""Native fan-out via Send; fan-in waits for all three creative specialists."""
from ..state import ProductionState
from ..runtime import apply

class ProductionCraftState(ProductionState):
    pass
BRANCHES = ('cinematography', 'voice', 'music')

def fan_out(state):
    from langgraph.types import Send
    return [Send(key, dict(state)) for key in BRANCHES]

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(ProductionCraftState)
    g.add_node('screenwriter', rt.node('writer'))
    g.add_node('cinematography', rt.node('cinematography'))
    g.add_node('voice', rt.node('voice'))
    g.add_node('music', rt.node('music'))
    g.add_node('continuity', rt.node('continuity'))
    g.add_node('editing', rt.node('editing'))
    g.add_edge(START, 'screenwriter')
    g.add_conditional_edges('screenwriter', fan_out, list(BRANCHES))
    g.add_edge(list(BRANCHES), 'continuity')
    g.add_edge('continuity', 'editing')
    g.add_edge('editing', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('writer', s))
    snapshot = dict(s)
    snapshot['outputs'] = dict(s['outputs'])
    snapshot['specialist_trace'] = dict(s['specialist_trace'])
    for key in BRANCHES:
        apply(s, rt.stage(key, snapshot))
    apply(s, rt.stage('continuity', s))
    apply(s, rt.stage('editing', s))
