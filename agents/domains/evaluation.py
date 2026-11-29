"""Global quality gate; targeted rework bounded to two attempts."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class EvaluationState(ProductionState):
    pass

def route(s) -> Literal['passed', 'repair', 'failed']:
    if s['review']['pass']:
        return 'passed'
    return 'repair' if s.get('repairs', 0) < 2 else 'failed'

def passed(s):
    return {'decisions': {'evaluation': 'passed'}}

def failed(s):
    return {'decisions': {'evaluation': 'blocked after bounded repair'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(EvaluationState)
    g.add_node('evaluate', rt.evaluate)
    g.add_node('repair', rt.repair)
    g.add_node('continuity_recheck', rt.node('continuity', force_rules=True))
    g.add_node('passed', passed)
    g.add_node('failed', failed)
    g.add_edge(START, 'evaluate')
    g.add_conditional_edges('evaluate', route, {'passed': 'passed', 'repair': 'repair', 'failed': 'failed'})
    g.add_edge('repair', 'continuity_recheck')
    g.add_edge('continuity_recheck', 'evaluate')
    g.add_edge('passed', END)
    g.add_edge('failed', END)
    return g.compile()

def local(rt, s):
    while True:
        apply(s, rt.evaluate(s))
        r = route(s)
        if r != 'repair':
            apply(s, passed(s) if r == 'passed' else failed(s))
            return
        apply(s, rt.repair(s))
        apply(s, rt.stage('continuity', s, force_rules=True))
