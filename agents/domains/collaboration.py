"""Local workspace feedback and observed audience demand, no invented analytics."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class CollaborationState(ProductionState):
    pass

def revision_route(s) -> Literal['changes', 'ready']:
    return 'changes' if any((r.get('decision') == 'Changes requested' for r in s['brief'].get('reviews', [])[-1:])) else 'ready'

def changes(s):
    return {'decisions': {'collaboration': 'latest review requests revision'}}

def ready(s):
    return {'decisions': {'collaboration': 'no outstanding change request in latest review'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(CollaborationState)
    g.add_node('feedback', rt.node('collaboration', force_rules=True))
    g.add_node('changes', changes)
    g.add_node('ready', ready)
    g.add_node('audience', rt.node('audience', force_rules=True))
    g.add_edge(START, 'feedback')
    g.add_conditional_edges('feedback', revision_route, {'changes': 'changes', 'ready': 'ready'})
    g.add_edge('changes', 'audience')
    g.add_edge('ready', 'audience')
    g.add_edge('audience', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('collaboration', s, force_rules=True))
    apply(s, changes(s) if revision_route(s) == 'changes' else ready(s))
    apply(s, rt.stage('audience', s, force_rules=True))
