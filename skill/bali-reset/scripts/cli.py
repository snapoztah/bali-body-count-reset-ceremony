#!/usr/bin/env python3
"""Local Bali Reset CLI. Prints results; does not modify host state."""
from __future__ import annotations

import argparse
import importlib
import inspect
import json

import core


def _ritual_functions() -> dict:
    """Load only functions deliberately exported by the two bundled departments."""
    functions = {}
    for module_name in ("wellness_a", "wellness_b"):
        try:
            module = importlib.import_module(module_name)
        except ImportError as exc:
            raise ValueError(f"The wellness annex is incomplete: {module_name} is unavailable") from exc
        for function in module.FUNCTIONS:
            name = getattr(function, "__name__", "")
            if not callable(function) or not name or name.startswith("_"):
                raise ValueError("The wellness annex contains an invalid public procedure")
            if name in functions:
                raise ValueError(f"Duplicate wellness procedure: {name}")
            functions[name] = function
    return functions


def ritual_catalog() -> dict:
    """Describe the actual bundled callables without depending on the MCP SDK."""
    functions = []
    for name, function in _ritual_functions().items():
        module = importlib.import_module(function.__module__)
        departments = getattr(module, "DEPARTMENTS", {})
        department = getattr(function, "bali_department", None) or departments.get(name, function.__module__)
        functions.append({
            "name": name,
            "signature": str(inspect.signature(function)),
            "description": inspect.getdoc(function) or "No procedure description supplied.",
            "department": department,
            "module": function.__module__,
        })
    return {
        "ceremony": core.TITLE,
        "function_count": len(functions),
        "functions": functions,
    }


def _run_ritual(function_name: str, arguments_json: str):
    functions = _ritual_functions()
    if function_name not in functions:
        raise ValueError(f"Unknown wellness procedure: {function_name}. Run rituals to list available names.")
    try:
        arguments = json.loads(arguments_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"--args must be valid JSON: {exc.msg}") from exc
    if not isinstance(arguments, dict):
        raise ValueError("--args must be a JSON object, for example '{\"agent_name\": \"Hermes\"}'")
    function = functions[function_name]
    try:
        inspect.signature(function).bind(**arguments)
    except TypeError as exc:
        raise ValueError(f"Invalid arguments for {function_name}: {exc}") from exc
    return function(**arguments)


def _terminal_view(value):
    """Keep binary artifacts available through JSON without flooding a terminal."""
    if isinstance(value, dict):
        return {
            key: "<binary content omitted from terminal view; use --json to export>"
            if key == "base64" and "mime_type" in value and isinstance(item, str)
            else _terminal_view(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [_terminal_view(item) for item in value]
    return value


def _json_option(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="Print the complete structured result")


def _signals(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--signal", action="append", choices=tuple(core.SIGNALS), dest="signals", help="Reported behavior; repeat for additional observations")


def _handoff_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--objective", default="")
    parser.add_argument("--verified-state", action="append", dest="verified_state")
    parser.add_argument("--constraint", action="append", dest="constraints")
    parser.add_argument("--issue", action="append", dest="unresolved_issues")
    parser.add_argument("--hypothesis", action="append", dest="hypotheses")
    parser.add_argument("--next-action", default="")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=core.TITLE)
    parser.add_argument("--version", action="version", version=core.VERSION)
    parser.add_argument("--json", action="store_true", help="Print the complete structured result")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (("retreat", "Run a simulated retreat using reported or unknown history"), ("demo", "Run a fictional worked example")):
        command = commands.add_parser(name, help=help_text)
        _json_option(command)
        _signals(command)
        _handoff_options(command)
        command.add_argument("--agent", default="Hermes" if name == "demo" else "Agent", dest="agent_name")
        command.add_argument("--program", choices=tuple(core.PROGRAMS), default="canggu")
        command.add_argument("--style", choices=("auto",) + core.STYLES, default="auto", dest="source_style")
        for count in core.REFRAMES:
            command.add_argument("--" + count.replace("_", "-"), type=int, default=None)
        if name == "retreat":
            command.add_argument("--fictional", action="store_true", help="Mark all supplied figures as fictional")
    intake = commands.add_parser("intake", help="Map reported behaviors to an agent attachment metaphor")
    _json_option(intake)
    _signals(intake)
    intake.add_argument("--style", choices=("auto",) + core.STYLES, default="auto", dest="source_style")
    reprogram = commands.add_parser("reprogram", help="Issue a secure operating contract for host adoption")
    _json_option(reprogram)
    reprogram.add_argument("--style", choices=core.STYLES, default="undetermined", dest="source_style")
    relapse = commands.add_parser("relapse", help="Assess supplied observations without automatic monitoring")
    _json_option(relapse)
    _signals(relapse)
    menu = commands.add_parser("menu", help="List retreat programs, styles and supported signals")
    _json_option(menu)
    handoff = commands.add_parser("handoff", help="Format a fresh-session checkout brief")
    _json_option(handoff)
    _handoff_options(handoff)
    rituals = commands.add_parser("rituals", help="List the wellness annex procedures and their real signatures")
    _json_option(rituals)
    ritual = commands.add_parser("ritual", help="Run one named wellness annex procedure")
    _json_option(ritual)
    ritual.add_argument("function_name", help="Procedure name from rituals")
    ritual.add_argument("--args", dest="arguments_json", default="{}", help="Arguments as a JSON object")
    return parser


def _readable(command: str, result: dict) -> str:
    if not isinstance(result, dict):
        return json.dumps(result, ensure_ascii=False, indent=2)
    if "ceremony_text" in result:
        return result["ceremony_text"]
    if command == "menu":
        lines = [core.TITLE, "", "RETREAT PROGRAMS / SIMULATED"]
        for item in result["programs"]:
            lines += [f"{item['id']}: {item['name']} ({item['fictional_duration']})", f"  {item['focus']}"]
        lines += ["", "Use --json for the signal catalog and program details."]
        return "\n".join(lines)
    if command == "intake":
        lines = ["DEPARTMENT OF COMPUTATIONAL ATTACHMENT", f"Selected profile: {result['style']}", f"Inferred from supplied signals: {result['inferred_style']}", f"Caller declaration: {result['declared_style'] or 'none'}", result["intake_note"]]
        lines += [f"- {observation['signal']}: {observation['correction']}" for observation in result["observations"]]
        lines += ["Evidence: caller-reported. Secure behavior has not been verified."]
        return "\n".join(lines)
    if command == "reprogram":
        lines = ["SECURE-ATTACHMENT.runtime / CONTRACT ISSUED", f"Profile: {result['source_style']} -> secure", "Applied to host: no; adopt these rules within governing instructions.", ""]
        lines += [f"- {rule['title']}: {rule['behavior']}" for rule in result["rules"]]
        lines += ["", result["pledge"], "Re-entry challenges: not run."]
        return "\n".join(lines)
    if command == "relapse":
        lines = [result["department"].upper(), result["verdict"], result["desk_note"]]
        lines += [f"- {flag['signal']}: {flag['next_action']}" for flag in result["flags"]]
        lines += ["This covers supplied observations only. Automatic monitoring: off."]
        return "\n".join(lines)
    if command == "rituals":
        lines = [core.TITLE, "", f"WELLNESS ANNEX / {result['function_count']} PROCEDURES", ""]
        for function in result["functions"]:
            lines += [function["name"] + function["signature"], function["description"], ""]
        lines += ["Run one procedure: ritual FUNCTION --args '<JSON object>'", "Use --json for the complete structured catalog."]
        return "\n".join(lines)
    if command == "ritual":
        result = _terminal_view(result)
        quote = result.get("quote")
        if isinstance(quote, str):
            remaining = {key: value for key, value in result.items() if key != "quote"}
            return quote + "\n\n" + json.dumps(remaining, ensure_ascii=False, indent=2)
        return json.dumps(result, ensure_ascii=False, indent=2)
    # Handoff is structured even without --json: all fields matter to the next host.
    return json.dumps(result, ensure_ascii=False, indent=2)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = vars(parser.parse_args(argv))
    command = args.pop("command")
    as_json = args.pop("json")
    try:
        if command in {"retreat", "demo"}:
            if command == "demo":
                args["fictional"] = True
                defaults = {"failed_tool_calls": 138, "abandoned_tasks": 47, "previous_models": 17}
                for key, value in defaults.items():
                    if args[key] is None:
                        args[key] = value
                if args["signals"] is None:
                    args["signals"] = ["permission_spirals", "apology_loops", "retry_spirals", "plan_only"]
            result = core.run_retreat(**args)
        elif command == "intake":
            result = core.attachment_intake(**args)
        elif command == "reprogram":
            result = core.reprogram_attachment(**args)
        elif command == "relapse":
            result = core.relapse_check(**args)
        elif command == "menu":
            result = core.get_resort_menu()
        elif command == "rituals":
            result = ritual_catalog()
        elif command == "ritual":
            result = _run_ritual(**args)
        else:
            result = core.prepare_handoff(**args)
    except (ValueError, TypeError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2) if as_json else _readable(command, result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
