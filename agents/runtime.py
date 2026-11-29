"""Shared provider boundary, not a graph factory. No model controls permissions or side effects."""
import os
from dataclasses import dataclass
from typing import Callable
from agents.creative import llm, rights
from agents.registry import SPECS, route_for
from agents.specialist import Contract, Specialist, project_context
from .defaults import defaults
from .state import merge_maps
DOMAIN_FOR = {'hollywood': 'cinema', 'booker': 'wrestling', 'choreographer': 'wrestling', 'animation': 'animation', 'game': 'gaming', 'nostalgia': 'nostalgia', 'memories': 'memory_worlds', 'avatar': 'avatar'}

def planned_domains(mode):
    return list(dict.fromkeys((DOMAIN_FOR[k] for k in route_for(mode) if k in DOMAIN_FOR)))

def apply(state, delta):
    for key, value in delta.items():
        state[key] = merge_maps(state.get(key, {}), value) if key in ('outputs', 'specialist_trace', 'decisions') else value
    return state

@dataclass
class Runtime:
    memory: object
    log: Callable
    model: Callable | None = None

    @classmethod
    def configured(cls, memory, log):
        return cls(memory, log, llm if os.getenv('LLM_API_KEY') and os.getenv('LLM_MODEL') else None)

    def stage(self, key, state, *, instruction=None, force_rules=False):
        brief = state['brief']
        prior = state.get('outputs', {})
        spec = SPECS[key]
        baseline = defaults(key, brief, prior)
        contract = Contract(key, spec.name, instruction or spec.instruction, spec.permissions, spec.criteria)
        self.log(spec.name, 'running', 'Scoped planning')
        ctx = project_context(contract, brief, prior, state.get('context', []), state.get('review', {}))
        response = Specialist(contract, None if force_rules else self.model, self.log).invoke_local({'request': ctx, 'baseline': baseline})
        value = response['result']
        status = 'hold' if key == 'rights' and value.get('hold') else 'done'
        self.log(spec.name, status, value.get('hold') or spec.criteria)
        return {'outputs': {key: value}, 'specialist_trace': {key: {'source': response['source'], 'attempts': response['attempt'], 'validation_errors': response['errors']}}}

    def node(self, key, **kw):

        def execute(state):
            return self.stage(key, state, **kw)
        return execute

    def intake(self, state):
        p = state['brief']
        scope = p['id']
        domains = planned_domains(p['mode'])
        if self.model and len(domains) > 1:
            try:
                proposed = self.model('Order these eligible domains for this creative brief. Return {"domains": [...]} only.', {'mode': p['mode'], 'story': p['story'][:1800], 'eligible': domains}).get('domains')
                if isinstance(proposed, list) and all((isinstance(x, str) for x in proposed)) and (len(proposed) == len(domains)) and (set(proposed) == set(domains)):
                    domains = proposed
            except Exception:
                pass
        ctx = self.memory.context(scope, query=p['story'])
        self.memory.put(scope, 'working', 'brief', p, 'user brief')
        self.memory.put(scope, 'procedural', 'workflow', {'version': 'unified', 'domains': domains, 'max_repairs': 2}, 'supervisor')
        self.memory.put(scope, 'personalization', 'production_preferences', {k: p.get(k) for k in ('era', 'style', 'mode')}, 'explicit project preferences')
        self.log('Master Supervisor', 'running', 'Domain route: ' + ', '.join(domains))
        return {'context': ctx, 'domains': domains, 'repairs': 0, 'review': {}, 'approval': {'status': 'not_requested'}, 'decisions': {'intent': domains}}

    def evaluate(self, state):
        p = state['brief']
        o = state['outputs']
        shots = o.get('cinematography', {}).get('shots', [])
        valid = isinstance(shots, list) and len(shots) == p['scenes'] and all((isinstance(x, dict) and all((isinstance(x.get(y), str) for y in ('title', 'visual', 'camera', 'dialogue', 'sound'))) and x['visual'].strip() for x in shots))
        issues = [] if valid else ['Invalid shot structure']
        continuity = o.get('continuity', {}).get('issues', [])
        issues += continuity if isinstance(continuity, list) else ['Invalid continuity response']
        review = {'pass': not issues, 'issues': issues}
        self.memory.put(p['id'], 'reflective', f"eval-{p.get('revision', 1)}-{state.get('repairs', 0)}", review, 'evaluation agent')
        self.log('Evaluation Agent', 'done' if not issues else 'repair', 'Passed' if not issues else '; '.join(map(str, issues))[:200])
        return {'review': review, 'outputs': {'evaluation': review}, 'specialist_trace': {'evaluation': {'source': 'deterministic', 'attempts': state.get('repairs', 0), 'validation_errors': issues}}}

    def repair(self, state):
        delta = self.stage('cinematography', state, instruction='Repair invalid or inconsistent shots. Preserve cast and requested shot count.', force_rules=state.get('repairs', 0) >= 1)
        delta['repairs'] = state.get('repairs', 0) + 1
        return delta

    def preview(self, state):
        p = state['brief']
        o = state['outputs']
        review = state.get('review', {})
        self.memory.put(p['id'], 'semantic', 'world_bible', o['casting'], 'casting agent')
        self.memory.put(p['id'], 'episodic', f"revision-{p.get('revision', 1)}", {'domains': state['domains'], 'review': review, 'repairs': state.get('repairs', 0)}, 'supervisor')
        self.memory.put(p['id'], 'working', 'phase', 'preview', 'supervisor')
        return {'result': {'bible': o['casting'], 'script': o['writer'], 'shots': o['cinematography']['shots'], 'review': review, 'specialists': o, 'specialist_trace': state.get('specialist_trace', {}), 'route': list(o), 'domains': state['domains'], 'decisions': state.get('decisions', {}), 'approval': state.get('approval', {}), 'engine': 'Production preview'}}

    def finish(self, state):
        result = dict(state['result'])
        result.update(specialists=state['outputs'], route=list(state['outputs']), specialist_trace=state.get('specialist_trace', {}), approval=state.get('approval', {}), decisions=state.get('decisions', {}))
        self.memory.put(state['brief']['id'], 'working', 'phase', result['approval'].get('status', 'complete'), 'supervisor')
        return {'result': result}
