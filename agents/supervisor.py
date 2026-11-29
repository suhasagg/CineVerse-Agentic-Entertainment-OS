"""Native graph hierarchy; graph children are compiled and attached directly.

Preview remains supported for existing productions. Opt-in native review pauses the
parent graph on its persisted thread; resume is a separate authenticated server action.
"""
from __future__ import annotations
import importlib.util, os
from contextlib import contextmanager
from typing import Literal
from .state import ProductionState
from .runtime import Runtime, apply
from .domains import cinema, wrestling, animation, gaming, nostalgia, avatar, memory_worlds, retrieval, production, collaboration, social, evaluation, rendering, approval
NATIVE = importlib.util.find_spec('langgraph') is not None
DOMAINS = {'cinema': cinema, 'wrestling': wrestling, 'animation': animation, 'gaming': gaming, 'nostalgia': nostalgia, 'avatar': avatar, 'memory_worlds': memory_worlds}
MARKERS = {'cinema': 'cinema', 'wrestling': 'wrestling', 'animation': 'animation', 'gaming': 'gaming', 'nostalgia': 'nostalgia', 'avatar': 'avatar', 'memory_worlds': 'memory_worlds'}

def next_domain(state):
    return next((key for key in state['domains'] if MARKERS[key] not in state.get('decisions', {})), 'craft')

def build(rt, checkpointer):
    from langgraph.graph import StateGraph, START, END
    from langgraph.types import Command

    def dispatch(state) -> Command[Literal['cinema', 'wrestling', 'animation', 'gaming', 'nostalgia', 'avatar', 'memory_worlds', 'craft']]:
        return Command(goto=next_domain(state))
    dispatch.__annotations__['return'] = Command[Literal['cinema', 'wrestling', 'animation', 'gaming', 'nostalgia', 'avatar', 'memory_worlds', 'craft']]
    g = StateGraph(ProductionState)
    g.add_node('intake', rt.intake)
    g.add_node('retrieval', retrieval.build(rt))
    g.add_node('dispatch', dispatch)
    g.add_edge(START, 'intake')
    g.add_edge('intake', 'retrieval')
    g.add_edge('retrieval', 'dispatch')
    for name, module in DOMAINS.items():
        g.add_node(name, module.build(rt))
        g.add_edge(name, 'dispatch')
    g.add_node('craft', production.build(rt))
    g.add_node('collaboration', collaboration.build(rt))
    g.add_node('quality', evaluation.build(rt))
    g.add_node('rights', rt.node('rights', force_rules=True))
    g.add_node('distribution', social.build(rt))
    g.add_node('preview', rt.preview)
    g.add_node('human', approval.human)
    g.add_node('held', approval.hold)
    g.add_node('no_interrupt', approval.preview)
    g.add_node('rendering', rendering.build(rt))
    g.add_node('finish', rt.finish)
    g.add_edge('craft', 'collaboration')
    g.add_edge('collaboration', 'quality')
    g.add_edge('quality', 'rights')
    g.add_edge('rights', 'distribution')
    g.add_edge('distribution', 'preview')
    g.add_conditional_edges('preview', approval.route, {'hold': 'held', 'human': 'human', 'preview': 'no_interrupt'})
    for name in ('human', 'held', 'no_interrupt'):
        g.add_edge(name, 'rendering')
    g.add_edge('rendering', 'finish')
    g.add_edge('finish', END)
    return g.compile(checkpointer=checkpointer)

@contextmanager
def saver(memory):
    if memory.dsn:
        from langgraph.checkpoint.postgres import PostgresSaver
        with PostgresSaver.from_conn_string(memory.dsn) as cp:
            cp.setup()
            yield cp
    else:
        from langgraph.checkpoint.sqlite import SqliteSaver
        with SqliteSaver.from_conn_string(str(memory.path.parent / 'checkpoints.sqlite')) as cp:
            yield cp

def config(p):
    return {'configurable': {'thread_id': f"{p['id']}:production:{p.get('revision', 1)}"}, 'recursion_limit': 160}

def run_graph(p, log, memory):
    if not NATIVE and os.getenv('CINEVERSE_REQUIRE_LANGGRAPH') == '1':
        raise RuntimeError('Install native LangGraph dependencies')
    rt = Runtime.configured(memory, log)
    if NATIVE:
        with saver(memory) as cp:
            graph = build(rt, cp)
            cfg = config(p)
            out = graph.invoke({'brief': p, 'outputs': {}, 'specialist_trace': {}, 'decisions': {}}, cfg)
            result = dict(out['result'])
            result['engine'] = 'Native LangGraph · domain graphs'
            if out.get('__interrupt__'):
                result['approval'] = {'status': 'pending', 'revision': p.get('revision', 1), 'engine': 'native interrupt', 'thread_id': cfg['configurable']['thread_id']}
            return result
    s = {'brief': p, 'outputs': {}, 'specialist_trace': {}, 'decisions': {}}
    apply(s, rt.intake(s))
    retrieval.local(rt, s)
    for key in s['domains']:
        DOMAINS[key].local(rt, s)
    production.local(rt, s)
    collaboration.local(rt, s)
    evaluation.local(rt, s)
    apply(s, rt.stage('rights', s, force_rules=True))
    social.local(rt, s)
    apply(s, rt.preview(s))
    r = approval.route(s)
    if r == 'hold':
        apply(s, approval.hold(s))
    elif r == 'human':
        result = s['result']
        result.update(engine='Offline compatibility · domain workflows', approval={'status': 'pending', 'revision': p.get('revision', 1), 'engine': 'local approval gate'})
        return result
    else:
        apply(s, approval.preview(s))
    rendering.local(rt, s)
    result = rt.finish(s)['result']
    result['engine'] = 'Offline compatibility · domain workflows'
    return result

def resume_graph(p, approved, log, memory):
    plan = p['plan']
    a = plan.get('approval', {})
    if a.get('status') != 'pending' or a.get('revision') != p.get('revision', 1):
        raise ValueError('Approval is missing or stale; regenerate the plan')
    if not isinstance(approved, bool):
        raise ValueError('Explicit boolean approval required')
    if a.get('engine') == 'native interrupt':
        if not NATIVE:
            raise RuntimeError('Native checkpoint runtime unavailable')
        from langgraph.types import Command
        with saver(memory) as cp:
            graph = build(Runtime.configured(memory, log), cp)
            cfg = config(p)
            if a.get('thread_id') != cfg['configurable']['thread_id']:
                raise ValueError('Invalid checkpoint thread')
            snap = graph.get_state(cfg)
            if not snap.next or 'human' not in snap.next:
                raise ValueError('No pending approval interrupt')
            out = graph.invoke(Command(resume={'approved': approved}), cfg)
            result = dict(out['result'])
            result['engine'] = 'Native LangGraph · domain graphs'
            return result
    result = dict(plan)
    result['approval'] = {**a, 'status': 'approved' if approved else 'rejected'}
    result['specialists'] = {**plan['specialists'], 'rendering': {'status': 'awaiting explicit render approval' if approved else 'blocked by human rejection'}}
    memory.put(p['id'], 'working', 'phase', result['approval']['status'], 'local approval gate')
    return result
