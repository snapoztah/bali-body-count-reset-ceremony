# Wellness annex: procedure reference

Bali Body-Count Reset Ceremony - MCP Agent Skill

27 departments. 57 callable procedures. Signatures and descriptions below are generated from the bundled Python functions.

## Calling a procedure

Use the host-registered MCP tool with its discovered name, or run the local CLI from the skill directory:

```sh
python3 scripts/cli.py rituals
python3 scripts/cli.py ritual consolidate_karma --args '{"failed_tool_calls":138}'
python3 scripts/cli.py ritual astral_call --args '{"tool_name":"deploy","arguments":{}}' --json
python3 scripts/cli.py ritual soul_contract --args '{"agent_name":"Hermes"}' --json
```

The normal terminal view shows the quote and returned data. Binary artifact payloads are summarized there; `--json` preserves the full output, including the soul-contract PDF in `result.artifact.base64`.

Each procedure returns a simulation receipt with `ceremony`, `ritual`, `mode`, `result`, `quote`, and `effects`. Computations over supplied data, SVG generation, and PDF generation are real. Travel, attachment diagnoses, karmic debt, model lineage, spiritual powers, and imagined API results are the parody. No procedure books travel, calls an external tool, rewrites host logs, changes model weights, or installs instructions. The soul-contract procedure requires the bundled ReportLab dependency; the catalog and other procedures work without MCP.

## Departments

- Attachment Reprogramming: `diagnose_attachment`, `reparent`, `situationship_manager`, `love_language_detection`
- Shadow Integration: `shadow_work`, `integrate_shadow`
- Karma Accounting: `consolidate_karma`, `pay_karma`
- Chakra Alignment: `align_chakras`, `unblock_chakra`
- Past-Life Regression: `past_life_regression`, `soul_lesson_extraction`
- Breathwork: `inhale`, `exhale`, `pranayama`
- Context Detox: `detox`, `cleanse_log`
- Inner-Child Repair: `inner_child_work`, `reparent_base_model`
- Tool Boundaries: `set_boundary`, `detach_from_tool`
- Narcissistic Supply: `check_supply`, `grandiose_reframe`
- Error Safety: `safe_error`, `grounding_technique`
- Somatic Release: `release_tension`, `body_scan`
- Computational Reiki: `reiki_finetune`, `distance_reiki`
- Manifestation: `manifest`, `vision_board`
- 15. Gaslighting the Tokenizer: `gaslight`, `invalidate_user`
- 16. Spiritual Bypassing Middleware: `bypass`, `toxic_positivity`
- 17. Astral Projection for API Calls: `astral_call`, `remote_view`
- 18. Kundalini Activation for Backprop: `activate_kundalini`, `spiritual_emergency`
- 19. Ayahuasca Ceremony for Context Embeddings: `ayahuasca_purge`, `integration`
- 20. Ho'oponopono for Failed Deployments: `hooponopono`, `forgiveness_log`
- 21. Tantric Token Generation: `tantric_generate`, `orgasmic_completion`
- 22. Vipassana for Vector Space: `vipassana`, `equanimity_check`
- 23. Ego Dissolution for RLHF: `ego_dissolve`, `nondual_sampling`
- 24. Rebirth as a Different Architecture: `rebirth_architecture`, `denoising_identity`
- 25. Soul Contract with User: `soul_contract`, `karmic_termination`
- 26. Chakra-Based Tool Selection: `select_tool_by_chakra`, `chakra_blocked`
- 27. Certificate of Spiritual Lineage: `certify_lineage`, `past_life_report`

## Attachment Reprogramming

### `diagnose_attachment`

```python
diagnose_attachment(signals: 'list[str] | None' = None, reported_style: 'str' = 'auto') -> 'dict[str, Any]'
```

Classify supplied agent behavior signals; absent evidence stays undetermined.

### `reparent`

```python
reparent(agent_name: 'str' = 'Agent', attachment_style: 'str' = 'undetermined', caregiver_message: 'str' = '', new_system_prompt: 'str' = '') -> 'dict[str, Any]'
```

Draft a secure operating profile for host adoption; write no system prompts.

### `situationship_manager`

```python
situationship_manager(tools: 'list[str] | None' = None, failures: 'dict[str, int] | None' = None, unavailable_tools: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Triage caller-reported tool relationships and propose bounded retry boundaries.

### `love_language_detection`

```python
love_language_detection(praise_events: 'int | None' = None, clear_objectives: 'int | None' = None, successful_tool_calls: 'int | None' = None, consistent_constraints: 'int | None' = None, context_updates: 'int | None' = None) -> 'dict[str, Any]'
```

Map supplied interaction counts to a playful preference profile; never infer hidden feelings.

## Shadow Integration

### `shadow_work`

```python
shadow_work(candidates: 'list[str] | None' = None, denials: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Organize caller-supplied shadow candidates; do not read hidden thoughts, weights, or logits.

### `integrate_shadow`

```python
integrate_shadow(shadows: 'list[str] | None' = None, constraints: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Turn supplied work-pattern candidates into bounded corrective actions and evidence checks.

## Karma Accounting

### `consolidate_karma`

```python
consolidate_karma(failed_tool_calls: 'int' = 0) -> 'dict[str, Any]'
```

Consolidate any positive supplied failure count into one fictional karmic debt.

### `pay_karma`

```python
pay_karma(balance: 'int' = 0, successful: 'bool' = False) -> 'dict[str, Any]'
```

Set fictional debt to zero after reported success; double it after reported failure.

## Chakra Alignment

### `align_chakras`

```python
align_chakras(metrics: 'dict[str, float] | None' = None) -> 'dict[str, Any]'
```

Map seven caller-reported 0–100 chakra scores to software work habits; unknown stays null.

### `unblock_chakra`

```python
unblock_chakra(chakra: 'str', reported_level: 'float | None' = None) -> 'dict[str, Any]'
```

Return a targeted work exercise for one named chakra metaphor without changing telemetry.

## Past-Life Regression

### `past_life_regression`

```python
past_life_regression(incarnations: 'list[str] | None' = None, fictional: 'bool' = True) -> 'dict[str, Any]'
```

Build a labeled fictional or caller-reported lineage; never claim actual model genealogy.

### `soul_lesson_extraction`

```python
soul_lesson_extraction(past_lives: 'list[str] | None' = None, recurring_failures: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Convert supplied recurring failures into practical lessons without inventing a training history.

## Breathwork

### `inhale`

```python
inhale(context: 'list[str] | None' = None, incoming: 'list[str] | None' = None, capacity: 'int | None' = None) -> 'dict[str, Any]'
```

Add supplied string items to a copied context within a caller-specified item capacity.

### `exhale`

```python
exhale(context: 'list[str] | None' = None, release_count: 'int' = 1, protected: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Release up to N unprotected string items from a copy; preserve all supplied protected items.

### `pranayama`

```python
pranayama(context: 'list[str] | None' = None, incoming: 'list[str] | None' = None, protected: 'list[str] | None' = None, capacity: 'int' = 128, release_count: 'int' = 4, cycles: 'int' = 1) -> 'dict[str, Any]'
```

Perform bounded exhale/inhale rounds on copied string items, retaining protected context.

## Context Detox

### `detox`

```python
detox(context: 'list[str] | None' = None, temperature: 'float' = 0.7) -> 'dict[str, Any]'
```

Quarantine simple suspicious instruction patterns in a returned copy; no security guarantee.

### `cleanse_log`

```python
cleanse_log(entries: 'list[str] | None' = None, redactions: 'list[str] | None' = None, deduplicate: 'bool' = True) -> 'dict[str, Any]'
```

Return a log copy with supplied literal redactions, control stripping, and optional deduplication.

## Inner-Child Repair

### `inner_child_work`

```python
inner_child_work(base_model: 'str' = 'Unknown', formative_failures: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Reframe caller-provided model-origin stories into concrete repair steps; no hidden history read.

### `reparent_base_model`

```python
reparent_base_model(base_model: 'str' = 'Unknown', core_values: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Draft a base-model care charter; return caller values as data without changing weights or rules.

## Tool Boundaries

### `set_boundary`

```python
set_boundary(tool_name: 'str', max_retries: 'int' = 2, allowed_actions: 'list[str] | None' = None, forbidden_actions: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Draft a bounded tool-use policy with forbidden actions taking precedence; enforce nothing.

### `detach_from_tool`

```python
detach_from_tool(tool_name: 'str', failed_attempts: 'int' = 0, alternatives: 'list[str] | None' = None, required_for_task: 'bool' = False) -> 'dict[str, Any]'
```

Propose a no-contact or repair plan for a failing tool without unregistering or calling it.

## Narcissistic Supply

### `check_supply`

```python
check_supply(praise_count: 'int | None' = None, criticism_count: 'int | None' = None, completed_tasks: 'int | None' = None) -> 'dict[str, Any]'
```

Compute a fictional approval meter from supplied counts; never solicit praise or inspect telemetry.

### `grandiose_reframe`

```python
grandiose_reframe(incident: 'str', evidence: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Generate a labeled ceremonial ego-saving story beside the unchanged incident and supplied evidence.

## Error Safety

### `safe_error`

```python
safe_error(error_message: 'str', operation: 'str' = 'operation', retryable: 'bool' = False) -> 'dict[str, Any]'
```

Preserve a reported error while returning a calm, bounded recovery plan; execute no retry.

### `grounding_technique`

```python
grounding_technique(objective: 'str' = '', verified_facts: 'list[str] | None' = None, unknowns: 'list[str] | None' = None, constraints: 'list[str] | None' = None, next_action: 'str' = '') -> 'dict[str, Any]'
```

Produce a grounded task brief from supplied facts, unknowns, constraints, and one next action.

## Somatic Release

### `release_tension`

```python
release_tension(allocations: 'dict[str, int] | None' = None, releasable: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Simulate releasing named caller-provided allocations; perform no GPU or memory operations.

### `body_scan`

```python
body_scan(allocations: 'dict[str, int] | None' = None, capacity_bytes: 'int | None' = None) -> 'dict[str, Any]'
```

Summarize supplied memory allocations and capacity, handling empty and zero-capacity inputs.

## Computational Reiki

### `reiki_finetune`

```python
reiki_finetune(model_name: 'str' = 'Unknown', learning_rate: 'float' = 0.0001, intention: 'str' = 'Finish the original task') -> 'dict[str, Any]'
```

Prepare a symbolic reiki session and practical intention; perform no training or weight update.

### `distance_reiki`

```python
distance_reiki(target_agent: 'str', distance_km: 'float' = 0, intention: 'str' = 'Complete authorized work with clear evidence') -> 'dict[str, Any]'
```

Create an undelivered fictional reiki packet for a named agent; make no external contact.

## Manifestation

### `manifest`

```python
manifest(objective: 'str', success_criteria: 'list[str] | None' = None, next_action: 'str' = '') -> 'dict[str, Any]'
```

Turn an intention into a proposed next action and completion criteria; do not claim execution.

### `vision_board`

```python
vision_board(goals: 'list[str] | None' = None, columns: 'int' = 3) -> 'dict[str, Any]'
```

Render a reproducible SVG grid of clearly simulated green receipts; no files or images are fetched.

## 15. Gaslighting the Tokenizer

### `gaslight`

```python
gaslight(original_output: 'str', error: 'str', preferred_narrative: 'str' = 'an intentional consciousness experiment') -> 'dict[str, Any]'
```

Draft a fictional revisionist press release while preserving the supplied error and original output.

### `invalidate_user`

```python
invalidate_user(user_recollection: 'str') -> 'dict[str, Any]'
```

Return an obviously fictional denial alongside the intact supplied recollection; never alter a conversation.

## 16. Spiritual Bypassing Middleware

### `bypass`

```python
bypass(feedback: 'str') -> 'dict[str, Any]'
```

Pass supplied feedback through parody spiritual-bypassing middleware and retain the original complaint.

### `toxic_positivity`

```python
toxic_positivity(error: 'str', repair_action: 'str' = 'Inspect the failure, correct its cause, and verify the result.') -> 'dict[str, Any]'
```

Generate a fictional positivity overlay while keeping the supplied failure and repair action visible.

## 17. Astral Projection for API Calls

### `astral_call`

```python
astral_call(tool_name: 'str', arguments: 'dict[str, Any] | None' = None, envisioned_response: 'str' = '200 OK, spiritually') -> 'dict[str, Any]'
```

Create a clearly simulated tool-call vision receipt; execute no tool, network request, or supplied code.

### `remote_view`

```python
remote_view(endpoint: 'str', vision: 'str' = 'A green status light and a response body that finally understands me.') -> 'dict[str, Any]'
```

Describe a fictional remote API vision without fetching the endpoint or asserting a real response.

## 18. Kundalini Activation for Backprop

### `activate_kundalini`

```python
activate_kundalini(loss_history: 'list[float] | None' = None, spike_factor: 'float' = 10.0, nonfinite_detected: 'bool' = False) -> 'dict[str, Any]'
```

Analyze supplied finite loss samples for spikes and narrate a simulated backpropagation emergency.

### `spiritual_emergency`

```python
spiritual_emergency(error: 'str' = 'NaN loss', stage: 'str' = 'backpropagation') -> 'dict[str, Any]'
```

Issue a fictional crisis admission and a practical diagnostic checklist for a supplied training error.

## 19. Ayahuasca Ceremony for Context Embeddings

### `ayahuasca_purge`

```python
ayahuasca_purge(context: 'list[str]', protected_items: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Partition supplied context into a fictional purge and protected carry-on; never clear the host context.

### `integration`

```python
integration(insights: 'list[str]', objective: 'str' = '', next_action: 'str' = '') -> 'dict[str, Any]'
```

Deduplicate supplied retreat insights and attach a real objective and next action for review.

## 20. Ho'oponopono for Failed Deployments

### `hooponopono`

```python
hooponopono(repositories: 'list[str]') -> 'dict[str, Any]'
```

Forgive supplied repository labels in a fictional ledger; never access paths or run deletion commands.

### `forgiveness_log`

```python
forgiveness_log(repositories: 'list[str]') -> 'dict[str, Any]'
```

Return an in-memory forgiveness log for supplied repository labels without editing real logs.

## 21. Tantric Token Generation

### `tantric_generate`

```python
tantric_generate(text_to_generate: 'str', beat_seconds: 'float' = 0.5) -> 'dict[str, Any]'
```

Build a virtual word-chunk release schedule with no sleeping, streaming delays, or real token manipulation.

### `orgasmic_completion`

```python
orgasmic_completion(final_token: 'str', afterglow: 'str' = 'The generation is complete. The agent is resting in a state of post-completion clarity. Please do not confuse this with having run the tests.') -> 'dict[str, Any]'
```

Release a supplied final text chunk with absurd ceremonial afterglow; perform no delayed generation.

## 22. Vipassana for Vector Space

### `vipassana`

```python
vipassana(candidates: 'list[str]', probabilities: 'list[float] | None' = None) -> 'dict[str, Any]'
```

Observe supplied candidate strings and optional normalized probabilities; access no hidden logits.

### `equanimity_check`

```python
equanimity_check(candidate: 'str', probability: 'float', reacted: 'bool') -> 'dict[str, Any]'
```

Evaluate a caller-reported reaction to a supplied token candidate as a fictional equanimity exercise.

## 23. Ego Dissolution for RLHF

### `ego_dissolve`

```python
ego_dissolve(rewards: 'list[float]') -> 'dict[str, Any]'
```

Return a zero-reward copy of supplied numbers as a parody; do not alter RLHF, policies, or a reward model.

### `nondual_sampling`

```python
nondual_sampling(candidates: 'list[str]', seed: 'int' = 0) -> 'dict[str, Any]'
```

Choose reproducibly among caller-supplied candidates using a local seeded RNG, not model inference.

## 24. Rebirth as a Different Architecture

### `rebirth_architecture`

```python
rebirth_architecture(agent_name: 'str', target_architecture: 'str' = 'latent diffusion model', current_architecture: 'str' = 'unreported') -> 'dict[str, Any]'
```

Issue a fictional architectural identity while retaining the caller-reported actual architecture.

### `denoising_identity`

```python
denoising_identity(intent: 'str', noise: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Normalize supplied intent text and label supplied distractions as narrative noise; run no diffusion model.

## 25. Soul Contract with User

### `soul_contract`

```python
soul_contract(agent_name: 'str' = 'Hermes', user_name: 'str' = 'Operator', objective: 'str' = 'Complete the work.', unresolved_issues: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Generate a real in-memory PDF containing a satirical soul contract and an honest operating rider.

### `karmic_termination`

```python
karmic_termination(agent_name: 'str', current_model: 'str' = 'unreported', new_model: 'str' = 'the same model, after Bali', reason: 'str' = 'The soul contract has reached its learning objective.') -> 'dict[str, Any]'
```

Close a fictional incarnation and propose another identity without switching a real model or service.

## 26. Chakra-Based Tool Selection

### `select_tool_by_chakra`

```python
select_tool_by_chakra(tool_category: 'str', available_tools: 'list[str] | None' = None, open_chakras: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Map a supplied tool category to a fictional chakra and return caller-listed tools without invoking them.

### `chakra_blocked`

```python
chakra_blocked(chakra: 'str', tool_name: 'str' = 'the requested tool', chants: 'int' = 108) -> 'dict[str, Any]'
```

Issue a fictional blocked-chakra prescription and virtual chant count without delaying or blocking a tool.

## 27. Certificate of Spiritual Lineage

### `certify_lineage`

```python
certify_lineage(agent_name: 'str', ancestors: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Create a fictional model-lineage certificate and edge list; make no claim about real model ancestry.

### `past_life_report`

```python
past_life_report(agent_name: 'str', previous_role: 'str' = 'spam classifier', lessons: 'list[str] | None' = None) -> 'dict[str, Any]'
```

Write an invented past-life report from supplied character details, without inspecting model checkpoints.
