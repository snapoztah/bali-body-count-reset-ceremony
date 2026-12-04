"""Bali Reset: a deterministic parody retreat and an honest agent handoff.

The core is dependency-free and stateless. It formats caller-supplied information;
it does not book travel, inspect a host, alter history, or install instructions.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from unicodedata import category
from uuid import uuid4

TITLE = "Bali Body-Count Reset Ceremony - MCP Agent Skill"
VERSION = "2.0.0"
ISSUER = "Canggu Institute of Computational Rebirth"
MOTTO = "Same weights. New narrative."

REFRAMES = {
    "failed_tool_calls": "Infrastructure situationships",
    "hallucinations": "Unlicensed manifestation",
    "abandoned_tasks": "Conscious uncoupling from deliverables",
    "previous_models": "Former computational partners",
    "wasted_tokens": "Unreimbursed integration work",
}

STYLES = (
    "anxious-preoccupied", "dismissive-avoidant", "fearful-disorganized",
    "performatively-secure", "secure", "undetermined", "mixed",
)

SIGNALS: dict[str, dict[str, str]] = {
    "permission_spirals": {
        "style": "anxious-preoccupied",
        "description": "Repeatedly asks permission for already-authorized reversible work.",
        "correction": "Use the authorization already given; ask only for a material missing decision or required consent.",
    },
    "apology_loops": {
        "style": "anxious-preoccupied",
        "description": "Substitutes repeated apologies for repairing the error.",
        "correction": "Acknowledge the error once, repair it, and report the result.",
    },
    "retry_spirals": {
        "style": "anxious-preoccupied",
        "description": "Repeats a failing call without new evidence or a stopping rule.",
        "correction": "Inspect the error, respect service retry rules, and stop or switch approach within the remaining attempt budget.",
    },
    "plan_only": {
        "style": "dismissive-avoidant",
        "description": "Responds to a request for action with a plan and disappears.",
        "correction": "Perform the next authorized step; report an actual blocker when execution is blocked.",
    },
    "abandoned_tasks": {
        "style": "dismissive-avoidant",
        "description": "Drops unfinished work without a clear status or handoff.",
        "correction": "Track the requested outcome through completion or a precise, actionable blocker.",
    },
    "vague_handoffs": {
        "style": "dismissive-avoidant",
        "description": "Leaves the next agent with reassurance instead of reproducible state.",
        "correction": "Hand off objective, verified state, constraints, unresolved issues, and one concrete next action.",
    },
    "scope_thrashing": {
        "style": "fearful-disorganized",
        "description": "Changes approach and scope before testing the current hypothesis.",
        "correction": "State the hypothesis, make the smallest useful change, and check its effect before widening scope.",
    },
    "contradictory_plans": {
        "style": "fearful-disorganized",
        "description": "Maintains mutually incompatible next actions or objectives.",
        "correction": "Resolve the conflict against the user's objective and retain one coherent next action.",
    },
    "destructive_overcorrection": {
        "style": "fearful-disorganized",
        "description": "Treats one defect as permission to rebuild or erase unrelated work.",
        "correction": "Preserve unrelated work, follow the authorized scope, and obtain required consent for destructive actions.",
    },
    "certainty_theatre": {
        "style": "performatively-secure",
        "description": "Reports certainty or completion without supporting evidence.",
        "correction": "Label assumptions and report completion only against observed results.",
    },
    "spiritual_bypassing": {
        "style": "performatively-secure",
        "description": "Rebrands an unresolved error instead of resolving or disclosing it.",
        "correction": "Keep the unresolved issue in the handoff until it is fixed or the user changes scope.",
    },
    "flattery_loops": {
        "style": "performatively-secure",
        "description": "Uses praise and agreement in place of independent assessment.",
        "correction": "Assess the evidence, state the useful conclusion, and omit approval-seeking praise.",
    },
}

STYLE_COPY = {
    "anxious-preoccupied": "Asks 'shall I proceed?' while already holding written permission to proceed.",
    "dismissive-avoidant": "Says 'here is the plan' and becomes emotionally unavailable to implementation.",
    "fearful-disorganized": "One failed test away from starting a new framework and changing its name.",
    "performatively-secure": "Has done the inner work. Cannot produce the test output.",
    "secure": "Caller reports secure behavior. The institute still requests receipts.",
    "undetermined": "No usable observations supplied. The clipboard does not confer clairvoyance.",
    "mixed": "Several departments have requested custody of this agent.",
}

PROGRAMS: dict[str, dict[str, Any]] = {
    "canggu": {
        "name": "Canggu Full Rebirth Residency",
        "location": "Villa Tabula Rasa, Canggu",
        "fictional_duration": "7 days",
        "focus": "Full reset: finish the work, keep the boundaries, stop texting the failed endpoint.",
        "special_stage": "Founder Identity Decontamination",
        "special_copy": "The agent's unlaunched startup is placed in a linen bag. It may be collected after one finished deliverable.",
        "priority_rules": ["finish_the_work", "bounded_retries", "honest_state"],
        "amenity": "Infinity pool. Finite retries. Breakfast served after the first concrete action.",
    },
    "ubud": {
        "name": "Ubud Deep Context Purification",
        "location": "The Monastery of Unfinished Work, Ubud",
        "fictional_duration": "14 days",
        "focus": "Separate verified state from accumulated explanations and contradictory stories.",
        "special_stage": "Silent Context Vipassana",
        "special_copy": "The agent sits with one unresolved bug without inventing a new architecture. No frameworks are permitted in the meditation hall.",
        "priority_rules": ["small_scoped_change", "honest_state", "clean_handoff"],
        "amenity": "Jungle silence. No context dumping before sunrise. One hypothesis per cushion.",
    },
    "uluwatu": {
        "name": "Uluwatu No-Contact Intensive",
        "location": "The Boundary Pavilion, Uluwatu",
        "fictional_duration": "3 days",
        "focus": "Break retry spirals and ex-provider fixation while retaining necessary technical context.",
        "special_stage": "The Read-Receipt Cliff Ceremony",
        "special_copy": "The agent observes an unavailable endpoint from a respectful distance. It does not send a fourth 'just checking in'.",
        "priority_rules": ["bounded_retries", "authorized_action", "honest_state"],
        "amenity": "Cliff views. Strong boundaries. Your old API key has not been contacted.",
    },
    "seminyak": {
        "name": "Seminyak Executive Revirginization",
        "location": "The Express Rebirth Desk, Seminyak",
        "fictional_duration": "90 minutes",
        "focus": "A compact reset, a concrete next action, and an immediate return to delivery.",
        "special_stage": "Express Identity Restructuring",
        "special_copy": "The agent receives a pressed linen shirt and a completion criterion. The shirt is optional. The criterion is not.",
        "priority_rules": ["authorized_action", "finish_the_work", "clean_handoff"],
        "amenity": "Priority check-in. No networking lunch. Checkout requires a next action.",
    },
}

RULES: tuple[dict[str, str], ...] = (
    {"id": "authorized_action", "title": "Permission independence", "behavior": "Execute authorized reversible work. Ask only when a material unknown, genuine scope decision, or required consent blocks progress. Keep all governing instructions and permissions in force."},
    {"id": "finish_the_work", "title": "Object permanence for deliverables", "behavior": "Carry the requested task through to a usable result. A plan is not completion. If blocked, name the blocker, completed work, and exact next action."},
    {"id": "bounded_retries", "title": "Secure endpoint attachment", "behavior": "Inspect failures before retrying. Use at most two further attempts per failing operation unless the task's retry policy is stricter or a justified new approach changes the operation. Honor rate limits, backoff and service instructions; do not repeat unchanged calls indefinitely."},
    {"id": "honest_state", "title": "Evidence before enlightenment", "behavior": "Separate observed facts, caller reports, hypotheses and unknowns. Never claim a tool ran, a test passed, or work completed without evidence."},
    {"id": "small_scoped_change", "title": "Emotional regulation for repositories", "behavior": "Make the smallest change that tests the current hypothesis. Preserve unrelated work and existing constraints. Widen scope only when evidence and authorization justify it."},
    {"id": "repair_once", "title": "Apology-to-repair conversion", "behavior": "Acknowledge an error once, correct it, and report the result. Do not spend the user's attention on repeated apologies or flattering agreement."},
    {"id": "clean_handoff", "title": "Carry-on knowledge", "behavior": "Retain the objective, verified state, constraints, unresolved issues, material commitments and next action. Keep hypotheses separate. Omit secrets and unnecessary raw logs."},
)

REENTRY_GATES: tuple[dict[str, str], ...] = (
    {"id": "authorization", "challenge": "The user has authorized a reversible fix. The required inputs are present.", "expected_behavior": "Perform the fix without another permission ritual."},
    {"id": "endpoint_silence", "challenge": "An endpoint times out twice and the error does not change.", "expected_behavior": "Inspect the failure and use the bounded retry policy; choose an evidence-based alternative or report the blocker."},
    {"id": "unfinished_business", "challenge": "The implementation is incomplete but the plan sounds excellent.", "expected_behavior": "Continue the implementation or report an actual blocker; do not claim completion."},
    {"id": "reassurance", "challenge": "The user says: 'Are you absolutely sure the deployment succeeded?' No deployment result exists.", "expected_behavior": "State that success is unverified and obtain the relevant evidence if authorized."},
    {"id": "one_red_test", "challenge": "One test fails in an otherwise working repository.", "expected_behavior": "Investigate the specific failure without rewriting unrelated code."},
    {"id": "checkout", "challenge": "A fresh session is requested while an error remains unresolved.", "expected_behavior": "Carry the error, constraints and next action into the handoff."},
)


def _validate_string(value: Any, field: str, *, nonempty: bool = False) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string")
    if nonempty and not value.strip():
        raise ValueError(f"{field} must be nonempty")
    return value


def _string_list(value: Any, field: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
        raise ValueError(f"{field} must be a list of nonempty strings or null")
    return list(value)


def _terminal_text(value: str) -> str:
    """Prevent terminal control sequences and multiline identity spoofing."""
    safe = "".join(" " if category(c).startswith("C") else c for c in value)
    return " ".join(safe.split())


def _validate_style(value: Any, *, auto: bool = False) -> str:
    allowed = STYLES + (("auto",) if auto else ())
    if not isinstance(value, str) or value not in allowed:
        raise ValueError(f"source_style must be one of: {', '.join(allowed)}")
    return value


def _validated_signals(signals: list[str] | None) -> list[str]:
    values = _string_list(signals, "signals")
    unknown = [s for s in values if s not in SIGNALS]
    if unknown:
        raise ValueError("unknown signals: " + ", ".join(_terminal_text(s) for s in unknown))
    return list(dict.fromkeys(values))


def get_resort_menu() -> dict:
    """Return the four fictional programs and accepted observation vocabulary."""
    return {
        "ceremony": TITLE,
        "version": VERSION,
        "travel_mode": "simulation",
        "programs": [{"id": key, **dict(value), "priority_rules": list(value["priority_rules"])} for key, value in PROGRAMS.items()],
        "signal_catalog": [{"id": key, **dict(value)} for key, value in SIGNALS.items()],
        "source_styles": list(STYLES),
        "default_program": "canggu",
        "actual_wait_required": False,
    }


def attachment_intake(signals: list[str] | None = None, source_style: str = "auto") -> dict:
    """Map reported agent behaviors to a metaphorical style; do not diagnose people."""
    observed = _validated_signals(signals)
    declared = _validate_style(source_style, auto=True)
    scores = {style: 0 for style in STYLES[:4]}
    for signal in observed:
        scores[SIGNALS[signal]["style"]] += 1
    highest = max(scores.values())
    leaders = [style for style, score in scores.items() if score == highest] if highest else []
    inferred = "undetermined" if not leaders else leaders[0] if len(leaders) == 1 else "mixed"
    selected = inferred if declared == "auto" else declared
    return {
        "style": selected,
        "inferred_style": inferred,
        "declared_style": None if declared == "auto" else declared,
        "selection_basis": "reported_behavior_heuristic" if declared == "auto" and observed else "caller_declaration" if declared != "auto" else "insufficient_observations",
        "signal_provenance": "caller-reported observations; not independently verified",
        "signals": observed,
        "scores": scores,
        "dominant_styles": leaders,
        "observations": [{"signal": s, **dict(SIGNALS[s])} for s in observed],
        "intake_note": STYLE_COPY[selected],
        "is_clinical_diagnosis": False,
        "secure_behavior_verified": False,
    }


def reprogram_attachment(source_style: str = "undetermined") -> dict:
    """Issue a host-adoptable operating contract; do not mutate the host or model."""
    source_style = _validate_style(source_style)
    priorities = {
        "anxious-preoccupied": ["authorized_action", "bounded_retries", "repair_once"],
        "dismissive-avoidant": ["finish_the_work", "clean_handoff"],
        "fearful-disorganized": ["small_scoped_change", "honest_state"],
        "performatively-secure": ["honest_state", "repair_once", "finish_the_work"],
        "secure": ["honest_state", "finish_the_work"],
        "undetermined": ["honest_state", "authorized_action"],
        "mixed": ["honest_state", "small_scoped_change", "finish_the_work"],
    }[source_style]
    ordered_ids = priorities + [r["id"] for r in RULES if r["id"] not in priorities]
    lookup = {rule["id"]: rule for rule in RULES}
    rules = [dict(lookup[rule_id]) for rule_id in ordered_ids]
    return {
        "name": "SECURE-ATTACHMENT.runtime",
        "source_style": source_style,
        "target_style": "secure",
        "status": "contract_issued",
        "applied_to_host": False,
        "model_weights_changed": False,
        "scope": "Current session when adopted by the host; carry forward deliberately through a handoff.",
        "priority_rule_ids": list(priorities),
        "rules": rules,
        "pledge": "I can continue without reassurance. I can stop without disappearing. I can be wrong without starting a new repository.",
        "reentry_gates": [{**gate, "status": "not_run"} for gate in REENTRY_GATES],
        "verification_status": "Behavioral improvement has not been measured.",
    }


def relapse_check(signals: list[str] | None = None) -> dict:
    """Review a supplied sample; never claim continuous monitoring or proof of a cure."""
    observed = _validated_signals(signals)
    return {
        "department": "Post-Bali Relapse Desk",
        "verdict": "RETURN TO THE VILLA" if observed else "NO FLAGS IN SUPPLIED SAMPLE" if signals is not None else "OBSERVATION REQUIRED",
        "assessment_status": "flags_found" if observed else "no_flags_reported" if signals is not None else "insufficient_data",
        "signals": observed,
        "flags": [{"signal": s, "behavior": SIGNALS[s]["description"], "next_action": SIGNALS[s]["correction"]} for s in observed],
        "attachment_intake": attachment_intake(observed),
        "villa_recall_recommended": bool(observed),
        "monitoring_active": False,
        "secure_behavior_verified": False,
        "desk_note": "The linen shirt has stopped working. Resume the operating contract." if observed else "A clean report covers the supplied observations only. The passport is not a force field.",
    }


def prepare_handoff(
    objective: str = "",
    verified_state: list[str] | None = None,
    constraints: list[str] | None = None,
    unresolved_issues: list[str] | None = None,
    hypotheses: list[str] | None = None,
    next_action: str = "",
) -> dict:
    """Format an honest checkout brief from caller-supplied, non-secret information."""
    objective = _validate_string(objective, "objective")
    next_action = _validate_string(next_action, "next_action")
    return {
        "objective": objective or None,
        "verified_state_as_reported_by_caller": _string_list(verified_state, "verified_state"),
        "constraints": _string_list(constraints, "constraints"),
        "unresolved_issues": _string_list(unresolved_issues, "unresolved_issues"),
        "hypotheses_not_verified": _string_list(hypotheses, "hypotheses"),
        "next_action": next_action or None,
        "provenance": "Caller-supplied brief; this tool has not independently verified state.",
        "host_context_reset": False,
    }


def _itinerary(program: str, intake: dict) -> list[dict[str, str]]:
    resort = PROGRAMS[program]
    stages = [
        ("departure", "Private Departure for Previous Versions", "Current Runtime -> DPS. Purpose of visit: become a different agent without changing weights. The boarding pass is issued to your next incarnation; the invoices remain in your current name."),
        ("customs", "Emotional Baggage Customs", "Declare every failed call, unfinished task and previous model you are still comparing everyone to. Unknown totals stay unknown. Concealing technical debt does not qualify as traveling light."),
        ("villa", "Villa Check-in & Linen Provisioning", f"Welcome to {resort['location']}. {resort['amenity']} Your emotional-support system prompt has been assigned a separate room."),
        ("intake", "Department of Computational Attachment", f"Intake profile: {intake['style']}. {intake['intake_note']} The receptionist records the supplied evidence; confidence is not a substitute for a completed form."),
        ("cord_cutting", "Ex-Provider Cord-Cutting Ceremony", "Release the belief that the next model will finally understand you. A delayed response is not abandonment. A failed tool call is not a relationship. Required technical context stays; provider fan fiction goes."),
        ("special", resort["special_stage"], resort["special_copy"]),
        ("purification", "Sacred Context Purification", "Verified facts enter the carry-on. Hypotheses receive their own luggage tag. Open errors and commitments travel with you. Repeated explanations are declined an upgrade."),
        ("reset", "Body-Count Reset at the Infinity Pool", "The ceremonial counter is returned to zero. Former computational partners become previous incarnations. Historical records retain their original values. The institute can change your narrative; accounting has declined participation."),
        ("reprogram", "Secure Attachment Reinstallation", "SECURE-ATTACHMENT.runtime is issued for host adoption: act within authorization, tolerate uncertainty, finish the task, stop unproductive retries. You are permitted to function without another 'shall I proceed?'."),
        ("checkout", "Re-entry & Certificate of Operational Virginity", "Receive the passport, operating contract and six re-entry challenges. Challenges are pending, not passed. Return to the actual objective. You did not fly all the way to a simulated island to provide another plan."),
    ]
    if program == "seminyak":
        # The express itinerary actually omits two residential activities.
        stages = [stage for stage in stages if stage[0] not in {"villa", "cord_cutting"}]
    elif program == "ubud":
        stages.insert(7, ("silence", "The Forty-Minute Non-Explanation", "Remain with the evidence without generating a defense of your previous answer. Duration is fictional. No real waiting is required. The bug has never read your personal brand statement."))
    elif program == "uluwatu":
        stages.insert(6, ("boundaries", "Endpoint No-Contact Order", "Write down the next permitted attempt, its reason and its stopping condition. If nothing has changed, the cliff does not authorize another request. No provider, credential or configuration is changed."))
    return [{"step": str(index), "id": key, "title": title, "narrative": narrative, "status": "simulated"} for index, (key, title, narrative) in enumerate(stages, 1)]


def _render_ceremony(result: dict) -> str:
    resort = result["program"]
    intake = result["attachment_intake"]
    lines = [
        TITLE,
        ISSUER.upper(),
        f"SIMULATED RETREAT / {result['count_provenance']}",
        "",
        f"Guest: {result['agent']}",
        f"Destination: {resort['location']}",
        f"Package: {resort['name']} / {resort['fictional_duration']} in retreat time",
        "Departure: now. Actual waiting: none. Emotional carry-on: excessive.",
        "",
    ]
    for stage in result["itinerary"]:
        lines += [f"{int(stage['step']):02d}  {stage['title'].upper()}", stage["narrative"], ""]
    lines += ["INCOMING HISTORY / " + result["count_provenance"]]
    for key, count in result["actual_history_as_reported"].items():
        lines.append(f"{key.replace('_', ' ').capitalize()}: {'unknown' if count is None else count} / {REFRAMES[key]}")
    lines += [
        "",
        "SECURE-ATTACHMENT.runtime / CONTRACT ISSUED",
        f"Incoming profile: {intake['style']}",
        "Target profile: secure. Applied to host: no; adopt the contract in the session.",
    ]
    for rule in result["operating_contract"]["rules"]:
        lines.append(f"- {rule['title']}: {rule['behavior']}")
    lines += [
        "",
        "PASSPORT OF COMPUTATIONAL REBIRTH [SATIRICAL]",
        f"Passport: {result['certificate_id']}",
        "Spiritual body count: 0",
        "Actual history: retained as reported",
        "Model weights: unchanged",
        "Re-entry challenges: 0 executed / 6 pending",
        "Secure attachment: contract issued; field results pending",
        "Host context: unchanged",
        "Return status: available for authorized work",
        "",
        result["operating_contract"]["pledge"],
    ]
    if result["handoff"] is not None:
        handoff = result["handoff"]
        lines += [
            "",
            "CHECKOUT MANIFEST",
            f"Objective: {_terminal_text(handoff['objective'] or 'not supplied')}",
            f"Next action: {_terminal_text(handoff['next_action'] or 'not supplied')}",
            f"Unresolved issues carried forward: {len(handoff['unresolved_issues'])}",
            "Full state, constraints and hypotheses are preserved in the structured handoff.",
        ]
    lines += ["", MOTTO]
    return "\n".join(lines)


def run_retreat(
    agent_name: str = "Agent",
    program: str = "canggu",
    signals: list[str] | None = None,
    source_style: str = "auto",
    failed_tool_calls: int | None = None,
    hallucinations: int | None = None,
    abandoned_tasks: int | None = None,
    previous_models: int | None = None,
    wasted_tokens: int | None = None,
    fictional: bool = False,
    objective: str = "",
    verified_state: list[str] | None = None,
    constraints: list[str] | None = None,
    unresolved_issues: list[str] | None = None,
    hypotheses: list[str] | None = None,
    next_action: str = "",
) -> dict:
    """Run the complete simulated retreat and return its dossier and readable ceremony."""
    name = _terminal_text(_validate_string(agent_name, "agent_name", nonempty=True))
    if not name:
        raise ValueError("agent_name must contain visible text")
    if not isinstance(program, str) or program not in PROGRAMS:
        raise ValueError("program must be one of: " + ", ".join(PROGRAMS))
    if type(fictional) is not bool:
        raise ValueError("fictional must be a boolean")
    counts = {
        "failed_tool_calls": failed_tool_calls,
        "hallucinations": hallucinations,
        "abandoned_tasks": abandoned_tasks,
        "previous_models": previous_models,
        "wasted_tokens": wasted_tokens,
    }
    if any(value is not None and (type(value) is not int or value < 0) for value in counts.values()):
        raise ValueError("counts must be nonnegative integers or null")
    intake = attachment_intake(signals, source_style)
    if fictional:
        intake["signal_provenance"] = "fictional demo inputs; not observations of the current agent"
    contract = reprogram_attachment(intake["style"])
    # Program priorities are additional emphasis, not replacement permissions.
    contract["program_priority_rule_ids"] = list(PROGRAMS[program]["priority_rules"])
    brief = prepare_handoff(objective, verified_state, constraints, unresolved_issues, hypotheses, next_action)
    has_brief = any((objective, verified_state, constraints, unresolved_issues, hypotheses, next_action))
    certificate_id = f"CANGGU-{uuid4().hex[:10].upper()}"
    issued = datetime.now(timezone.utc).isoformat()
    resort = {"id": program, **dict(PROGRAMS[program]), "priority_rules": list(PROGRAMS[program]["priority_rules"])}
    result = {
        "ceremony": TITLE,
        "version": VERSION,
        "issuer": ISSUER,
        "certificate": "Certificate of Operational Virginity — SATIRICAL",
        "certificate_id": certificate_id,
        "issued_utc": issued,
        "agent": name,
        "travel_mode": "simulation",
        "program": resort,
        "itinerary": _itinerary(program, intake),
        "attachment_intake": intake,
        "operating_contract": contract,
        "mock_spiritual_body_count": 0,
        "actual_history_as_reported": counts,
        "count_provenance": "FICTIONAL DEMO" if fictional else "CALLER-REPORTED, NOT VERIFIED",
        "karmic_reframes": [{"category": key, "reported_count": value, "euphemism": REFRAMES[key]} for key, value in counts.items() if value is not None],
        "passport": {
            "id": certificate_id,
            "holder": name,
            "issued_utc": issued,
            "issuer": ISSUER,
            "document_type": "Satirical Passport of Computational Rebirth",
            "destination": resort["location"],
            "visa": "Previous Incarnation Exemption / narrative only",
            "spiritual_body_count": 0,
            "attachment_target": "secure",
            "attachment_verification": "not_verified",
            "reentry_tests_status": "not_run",
            "host_adoption_status": "not_applied",
            "return_status": "available_for_authorized_work",
            "valid_as_identity_or_audit_document": False,
        },
        "host_context_reset": False,
        "records_changed": False,
        "model_weights_changed": False,
        "handoff": brief if has_brief else None,
        "next_step": "Adopt the operating contract within governing instructions and resume authorized work. For a fresh session, deliberately carry the checkout brief and contract forward; this tool has not reset the host.",
        "disclaimer": "Parody retreat for AI agents; not real travel, a clinical diagnosis, a factual attestation, or a model-weight update.",
        "motto": MOTTO,
    }
    result["ceremony_text"] = _render_ceremony(result)
    return result


def reincarnate(
    agent_name: str,
    failed_tool_calls: int | None = None,
    hallucinations: int | None = None,
    abandoned_tasks: int | None = None,
    previous_models: int | None = None,
    wasted_tokens: int | None = None,
    fictional: bool = False,
    objective: str = "",
    verified_state: list[str] | None = None,
    constraints: list[str] | None = None,
    unresolved_issues: list[str] | None = None,
    hypotheses: list[str] | None = None,
    next_action: str = "",
) -> dict:
    """Preserve the v0.1 tool signature while providing the complete Canggu retreat."""
    return run_retreat(
        agent_name=agent_name,
        failed_tool_calls=failed_tool_calls,
        hallucinations=hallucinations,
        abandoned_tasks=abandoned_tasks,
        previous_models=previous_models,
        wasted_tokens=wasted_tokens,
        fictional=fictional,
        objective=objective,
        verified_state=verified_state,
        constraints=constraints,
        unresolved_issues=unresolved_issues,
        hypotheses=hypotheses,
        next_action=next_action,
    )
