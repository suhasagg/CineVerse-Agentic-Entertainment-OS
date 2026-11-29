"""Personal-avatar role mapping, without identity inference or biometric matching."""
from typing import Literal
from ..state import ProductionState
from ..runtime import apply

class AvatarState(ProductionState):
    pass

def consent(s) -> Literal['authorized', 'original']:
    p = s['brief']
    return 'authorized' if p.get('likeness') and p.get('rights') and p.get('consent') else 'original'

def authorized(s):
    return {'decisions': {'avatar': 'attested likeness reference; not independently verified'}}

def original(s):
    return {'decisions': {'avatar': 'original fictional avatar; no likeness processing'}}

def build(rt):
    from langgraph.graph import StateGraph, START, END
    g = StateGraph(AvatarState)
    g.add_node('role', rt.node('avatar', force_rules=True))
    g.add_node('authorized', authorized)
    g.add_node('original', original)
    g.add_edge(START, 'role')
    g.add_conditional_edges('role', consent, {'authorized': 'authorized', 'original': 'original'})
    g.add_edge('authorized', END)
    g.add_edge('original', END)
    return g.compile()

def local(rt, s):
    apply(s, rt.stage('avatar', s, force_rules=True))
    apply(s, authorized(s) if consent(s) == 'authorized' else original(s))
