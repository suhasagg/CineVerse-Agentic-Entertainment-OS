# Native graph source map

All paths refer to the consolidated source tree. The entrypoint `app.py` imports `agents.supervisor` directly. Child graphs are registered in `agents/supervisor.py`; `agents/specialist.py` is a shared provider validation boundary.

| Source | Primitive | Code |
|---|---|---|
| `agents/domains/animation.py:23` | `StateGraph` | `StateGraph(AnimationState)` |
| `agents/domains/animation.py:29` | `add_conditional_edges` | `g.add_conditional_edges('world', style_route, {'handdrawn': 'handdrawn', 'dimensional': 'dimensional'})` |
| `agents/domains/approval.py:12` | `interrupt` | `interrupt({'kind': 'production_approval', 'project': p['id'], 'revision': p.get('revision', 1), 'title': p['title'], 'shots': p['scenes']})` |
| `agents/domains/avatar.py:21` | `StateGraph` | `StateGraph(AvatarState)` |
| `agents/domains/avatar.py:26` | `add_conditional_edges` | `g.add_conditional_edges('role', consent, {'authorized': 'authorized', 'original': 'original'})` |
| `agents/domains/cinema.py:22` | `StateGraph` | `StateGraph(CinemaState)` |
| `agents/domains/cinema.py:29` | `add_conditional_edges` | `g.add_conditional_edges('pacing', route, {'lock': 'lock', 'rewrite': 'rewrite'})` |
| `agents/domains/collaboration.py:20` | `StateGraph` | `StateGraph(CollaborationState)` |
| `agents/domains/collaboration.py:26` | `add_conditional_edges` | `g.add_conditional_edges('feedback', revision_route, {'changes': 'changes', 'ready': 'ready'})` |
| `agents/domains/evaluation.py:22` | `StateGraph` | `StateGraph(EvaluationState)` |
| `agents/domains/evaluation.py:29` | `add_conditional_edges` | `g.add_conditional_edges('evaluate', route, {'passed': 'passed', 'repair': 'repair', 'failed': 'failed'})` |
| `agents/domains/gaming.py:23` | `StateGraph` | `StateGraph(GameState)` |
| `agents/domains/gaming.py:29` | `add_conditional_edges` | `g.add_conditional_edges('level', view, {'pov': 'pov', 'third_person': 'third_person'})` |
| `agents/domains/memory_worlds.py:20` | `StateGraph` | `StateGraph(MemoryWorldState)` |
| `agents/domains/memory_worlds.py:25` | `add_conditional_edges` | `g.add_conditional_edges('reconstruct', source_route, {'reference': 'reference', 'text_only': 'text_only'})` |
| `agents/domains/nostalgia.py:21` | `StateGraph` | `StateGraph(NostalgiaState)` |
| `agents/domains/nostalgia.py:26` | `add_conditional_edges` | `g.add_conditional_edges('era_design', consent_route, {'period': 'period', 'restricted': 'restricted'})` |
| `agents/domains/production.py:11` | `Send` | `Send(key, dict(state))` |
| `agents/domains/production.py:15` | `StateGraph` | `StateGraph(ProductionCraftState)` |
| `agents/domains/production.py:23` | `add_conditional_edges` | `g.add_conditional_edges('screenwriter', fan_out, list(BRANCHES))` |
| `agents/domains/rendering.py:17` | `StateGraph` | `StateGraph(RenderState)` |
| `agents/domains/rendering.py:22` | `add_conditional_edges` | `g.add_conditional_edges('policy', route, {'hold': 'hold', 'contract': 'contract'})` |
| `agents/domains/retrieval.py:17` | `StateGraph` | `StateGraph(RetrievalState)` |
| `agents/domains/retrieval.py:23` | `add_conditional_edges` | `g.add_conditional_edges('retrieve', asset_route, {'reference_cast': 'reference_cast', 'original_cast': 'original_cast'})` |
| `agents/domains/social.py:21` | `StateGraph` | `StateGraph(DistributionState)` |
| `agents/domains/social.py:28` | `add_conditional_edges` | `g.add_conditional_edges('captions', sharing_route, {'private_draft': 'private_draft', 'composer': 'composer'})` |
| `agents/domains/wrestling.py:22` | `StateGraph` | `StateGraph(WrestlingState)` |
| `agents/domains/wrestling.py:30` | `add_conditional_edges` | `g.add_conditional_edges('check_card', route, {'choreograph': 'choreograph', 'rebook': 'rebook'})` |
| `agents/specialist.py:104` | `StateGraph` | `StateGraph(SpecialistState)` |
| `agents/specialist.py:107` | `add_conditional_edges` | `graph.add_conditional_edges('validate',self.route,{'accept':'accept','retry':'generate','fallback':'fallback'})` |
| `agents/supervisor.py:25` | `Command` | `Command(goto=next_domain(state))` |
| `agents/supervisor.py:27` | `StateGraph` | `StateGraph(ProductionState)` |
| `agents/supervisor.py:53` | `add_conditional_edges` | `g.add_conditional_edges('preview', approval.route, {'hold': 'held', 'human': 'human', 'preview': 'no_interrupt'})` |
| `agents/supervisor.py:133` | `Command` | `Command(resume={'approved': approved})` |
