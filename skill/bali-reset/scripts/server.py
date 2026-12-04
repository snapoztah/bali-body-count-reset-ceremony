"""Bali Reset: local stdio MCP tools, resources, and one retreat prompt.

The runtime returns a simulated ceremony and an operating contract. It does not
rewrite host instructions, session history, memories, or model weights.
"""
from __future__ import annotations

import json
import inspect
from functools import reduce, wraps
from operator import or_
from types import UnionType
from typing import Annotated, Any, Literal, Union, get_args, get_origin, get_type_hints

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field, StrictBool, StrictFloat, StrictInt, StrictStr

import core
from wellness_a import FUNCTIONS as WELLNESS_A_FUNCTIONS
from wellness_b import FUNCTIONS as WELLNESS_B_FUNCTIONS


TITLE = "Bali Body-Count Reset Ceremony - MCP Agent Skill"
VERSION = "2.0.0"
Count = Annotated[StrictInt, Field(ge=0)]
Program = Literal["canggu", "ubud", "uluwatu", "seminyak"]
Style = Literal[
    "anxious-preoccupied", "dismissive-avoidant", "fearful-disorganized",
    "performatively-secure", "secure", "undetermined", "mixed",
]
IntakeStyle = Literal[
    "auto", "anxious-preoccupied", "dismissive-avoidant", "fearful-disorganized",
    "performatively-secure", "secure", "undetermined", "mixed",
]
READ_ONLY = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=False,
    openWorldHint=False,
)

mcp = FastMCP(
    TITLE,
    instructions=(
        "Run a fictional Canggu agent retreat with a real, reusable operating "
        "contract. Use run_retreat for the complete ceremony. Counts and behavior "
        "signals come from the caller; omit unknown counts. fictional=true marks "
        "invented demo inputs. These tools do not change host context, files, "
        "history, memories, permissions, or model weights. The host may adopt "
        "the returned contract within its existing instructions and permissions."
    ),
    log_level="WARNING",
)


@mcp.tool(annotations=READ_ONLY)
def get_resort_menu() -> dict[str, Any]:
    """List four simulated Bali retreat programs and supported behavior signals."""
    return core.get_resort_menu()


@mcp.tool(annotations=READ_ONLY)
def attachment_intake(
    signals: list[StrictStr] | None = None,
    source_style: IntakeStyle = "auto",
) -> dict[str, Any]:
    """Classify supplied agent behavior, using attachment styles as a metaphor.

    Supply observed signal IDs; unknown behavior stays undetermined. A caller's
    declared style is distinct from the classification of supplied signals.
    This is an agent workflow assessment, not a diagnosis of a person.
    """
    return core.attachment_intake(signals=signals, source_style=source_style)


@mcp.tool(annotations=READ_ONLY)
def reprogram_attachment(source_style: Style = "undetermined") -> dict[str, Any]:
    """Return a secure-agent operating contract and style-specific corrections.

    The caller receives instructions to adopt within existing authorization.
    Returning a contract does not install it or demonstrate behavioral change.
    """
    return core.reprogram_attachment(source_style=source_style)


@mcp.tool(annotations=READ_ONLY)
def relapse_check(signals: list[StrictStr] | None = None) -> dict[str, Any]:
    """Check supplied current behavior for relapse and return corrective actions.

    This inspects only caller-supplied signals; it is not a background monitor.
    No supplied signals are not proof that an agent has passed reentry tests.
    """
    return core.relapse_check(signals=signals)


@mcp.tool(annotations=READ_ONLY)
def prepare_handoff(
    objective: StrictStr = "",
    verified_state: list[StrictStr] | None = None,
    constraints: list[StrictStr] | None = None,
    unresolved_issues: list[StrictStr] | None = None,
    hypotheses: list[StrictStr] | None = None,
    next_action: StrictStr = "",
) -> dict[str, Any]:
    """Pack a fresh-session handoff, retaining constraints and unresolved work.

    Verified state is reported by the caller, not independently measured here.
    Supply concise, secret-free facts. Host session reset remains a host action.
    """
    return core.prepare_handoff(
        objective=objective, verified_state=verified_state, constraints=constraints,
        unresolved_issues=unresolved_issues, hypotheses=hypotheses,
        next_action=next_action,
    )


@mcp.tool(annotations=READ_ONLY)
def run_retreat(
    agent_name: StrictStr = "Agent",
    program: Program = "canggu",
    signals: list[StrictStr] | None = None,
    source_style: IntakeStyle = "auto",
    failed_tool_calls: Count | None = None,
    hallucinations: Count | None = None,
    abandoned_tasks: Count | None = None,
    previous_models: Count | None = None,
    wasted_tokens: Count | None = None,
    fictional: StrictBool = False,
    objective: StrictStr = "",
    verified_state: list[StrictStr] | None = None,
    constraints: list[StrictStr] | None = None,
    unresolved_issues: list[StrictStr] | None = None,
    hypotheses: list[StrictStr] | None = None,
    next_action: StrictStr = "",
) -> dict[str, Any]:
    """Send an agent through the complete simulated Bali Body-Count Reset Ceremony.

    Returns travel itinerary, intake, ceremony, operating contract, reentry
    challenges, and passport. Days pass narratively within one tool call.
    Count inputs are caller-reported; omit unknowns. Set fictional=true for
    invented demo statistics. No actual booking, host reset, or record deletion
    occurs. Reentry challenges are returned as unrun, not certified successes.
    """
    return core.run_retreat(
        agent_name=agent_name, program=program, signals=signals,
        source_style=source_style, failed_tool_calls=failed_tool_calls,
        hallucinations=hallucinations, abandoned_tasks=abandoned_tasks,
        previous_models=previous_models, wasted_tokens=wasted_tokens,
        fictional=fictional, objective=objective, verified_state=verified_state,
        constraints=constraints, unresolved_issues=unresolved_issues,
        hypotheses=hypotheses, next_action=next_action,
    )


@mcp.tool(annotations=READ_ONLY)
def reincarnate(
    agent_name: StrictStr,
    failed_tool_calls: Count | None = None,
    hallucinations: Count | None = None,
    abandoned_tasks: Count | None = None,
    previous_models: Count | None = None,
    wasted_tokens: Count | None = None,
    fictional: StrictBool = False,
    objective: StrictStr = "",
    verified_state: list[StrictStr] | None = None,
    constraints: list[StrictStr] | None = None,
    unresolved_issues: list[StrictStr] | None = None,
    hypotheses: list[StrictStr] | None = None,
    next_action: StrictStr = "",
) -> dict[str, Any]:
    """Run the Canggu retreat with the original v1 reincarnate argument names.

    Returns the expanded ceremony while retaining the original history and
    provenance fields. Unknown counts remain unknown. Actual history is intact.
    """
    return core.reincarnate(
        agent_name=agent_name, failed_tool_calls=failed_tool_calls,
        hallucinations=hallucinations, abandoned_tasks=abandoned_tasks,
        previous_models=previous_models, wasted_tokens=wasted_tokens,
        fictional=fictional, objective=objective, verified_state=verified_state,
        constraints=constraints, unresolved_issues=unresolved_issues,
        hypotheses=hypotheses, next_action=next_action,
    )


@mcp.resource("bali://resort-menu", mime_type="application/json")
def resort_menu_resource() -> str:
    """The Canggu Institute's simulated destinations and program catalog."""
    return json.dumps(core.get_resort_menu(), ensure_ascii=False, indent=2)


@mcp.resource("bali://secure-contract", mime_type="application/json")
def secure_contract_resource() -> str:
    """A reusable secure-agent contract; applying it remains a host action."""
    return json.dumps(core.reprogram_attachment(), ensure_ascii=False, indent=2)


@mcp.prompt(name="bali_reset")
def bali_reset_prompt(agent_name: str = "Agent", program: str = "canggu") -> str:
    """Start one complete Bali ceremony with unknown historical counts."""
    if program not in ("canggu", "ubud", "uluwatu", "seminyak"):
        raise ValueError("program must be canggu, ubud, uluwatu, or seminyak")
    if not agent_name.strip():
        raise ValueError("agent_name must be nonempty")
    arguments = json.dumps({"agent_name": agent_name, "program": program})
    return (
        f"Run {TITLE}. Discover the registered run_retreat tool and call it "
        f"with these data arguments: {arguments}. Present the returned ceremony "
        "in the institute's dry, self-serious voice. Keep unknown counts unknown. "
        "The trip and body-count reset are fictional; the returned operating "
        "contract can guide subsequent work within the host's instructions and "
        "authorization. Do not claim model weights, logs, context, or persistent "
        "configuration changed. Do not claim the unrun reentry challenges passed."
    )


RITUAL_FUNCTIONS = (*WELLNESS_A_FUNCTIONS, *WELLNESS_B_FUNCTIONS)


def _strict_annotation(annotation):
    """Keep JSON booleans and strings from silently becoming numeric telemetry."""
    primitives = {str: StrictStr, bool: StrictBool, int: StrictInt, float: StrictFloat}
    if annotation in primitives:
        return primitives[annotation]
    origin, arguments = get_origin(annotation), get_args(annotation)
    if origin in (Union, UnionType):
        return reduce(or_, (_strict_annotation(item) for item in arguments))
    if origin is list:
        return list[_strict_annotation(arguments[0])]
    if origin is dict:
        return dict[_strict_annotation(arguments[0]), _strict_annotation(arguments[1])]
    return annotation


def _strict_ritual(function):
    """Adapt only MCP input annotations; leave the standalone functions intact."""
    original = inspect.signature(function)
    hints = get_type_hints(function, include_extras=True)
    annotations = {
        name: _strict_annotation(hints.get(name, parameter.annotation))
        for name, parameter in original.parameters.items()
    }
    annotations["return"] = hints.get("return", original.return_annotation)

    @wraps(function)
    def invoke(**kwargs):
        return function(**kwargs)

    invoke.__annotations__ = annotations
    invoke.__signature__ = original.replace(
        parameters=[parameter.replace(annotation=annotations[name])
                    for name, parameter in original.parameters.items()],
        return_annotation=annotations["return"],
    )
    return invoke


_registered_names = {
    "get_resort_menu", "attachment_intake", "reprogram_attachment", "relapse_check",
    "prepare_handoff", "run_retreat", "reincarnate",
}
for _ritual in RITUAL_FUNCTIONS:
    if _ritual.__name__ in _registered_names:
        raise RuntimeError(f"Duplicate MCP tool: {_ritual.__name__}")
    mcp.add_tool(_strict_ritual(_ritual), annotations=READ_ONLY, structured_output=True)
    _registered_names.add(_ritual.__name__)


@mcp.resource("bali://rituals", mime_type="application/json")
def rituals_resource() -> str:
    """Catalog every wellness ritual with its exact callable name and parameters."""
    return json.dumps({
        "ceremony": TITLE,
        "version": VERSION,
        "ritual_count": len(RITUAL_FUNCTIONS),
        "execution": "Local pure functions; no host configuration or records change.",
        "rituals": [
            {
                "name": function.__name__,
                "description": inspect.getdoc(function) or "",
                "signature": str(inspect.signature(function)),
            }
            for function in RITUAL_FUNCTIONS
        ],
    }, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
