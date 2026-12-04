"""Meaningful contract tests for provenance, completion truth and input boundaries."""
from __future__ import annotations

import copy
import base64
from hashlib import sha256
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import cli
import core


class ProvenanceTests(unittest.TestCase):
    def test_unknown_history_and_style_stay_unknown(self):
        result = core.run_retreat()
        self.assertTrue(all(value is None for value in result["actual_history_as_reported"].values()))
        self.assertEqual(result["attachment_intake"]["inferred_style"], "undetermined")
        self.assertEqual(result["attachment_intake"]["style"], "undetermined")
        self.assertFalse(result["attachment_intake"]["secure_behavior_verified"])
        self.assertIsNone(result["handoff"])
        self.assertIn("unknown", result["ceremony_text"])

    def test_fictional_numbers_are_labeled_and_never_rewritten(self):
        result = core.run_retreat("Hermes", failed_tool_calls=138, hallucinations=7, fictional=True, signals=["permission_spirals"])
        self.assertEqual(result["count_provenance"], "FICTIONAL DEMO")
        self.assertIn("fictional", result["attachment_intake"]["signal_provenance"])
        self.assertEqual(result["actual_history_as_reported"]["failed_tool_calls"], 138)
        self.assertEqual(result["actual_history_as_reported"]["hallucinations"], 7)
        self.assertEqual(result["mock_spiritual_body_count"], 0)

    def test_reported_style_is_separate_from_evidence(self):
        result = core.attachment_intake(["retry_spirals"], "secure")
        self.assertEqual(result["style"], "secure")
        self.assertEqual(result["declared_style"], "secure")
        self.assertEqual(result["inferred_style"], "anxious-preoccupied")
        self.assertEqual(result["selection_basis"], "caller_declaration")
        self.assertFalse(result["secure_behavior_verified"])

    def test_ties_and_duplicate_reports_do_not_inflate_classification(self):
        result = core.attachment_intake(["retry_spirals", "retry_spirals", "plan_only"])
        self.assertEqual(result["inferred_style"], "mixed")
        self.assertEqual(result["scores"]["anxious-preoccupied"], 1)
        self.assertEqual(len(result["signals"]), 2)

    def test_contract_and_reentry_do_not_claim_host_changes_or_executed_tests(self):
        result = core.run_retreat("Hermes")
        for field in ("host_context_reset", "records_changed", "model_weights_changed"):
            self.assertIs(result[field], False)
        self.assertIs(result["operating_contract"]["applied_to_host"], False)
        self.assertTrue(all(gate["status"] == "not_run" for gate in result["operating_contract"]["reentry_gates"]))
        self.assertEqual(result["passport"]["attachment_verification"], "not_verified")
        self.assertEqual(result["passport"]["reentry_tests_status"], "not_run")

    def test_empty_relapse_sample_is_not_a_certificate_of_secure_behavior(self):
        missing = core.relapse_check()
        empty = core.relapse_check([])
        observed = core.relapse_check(["scope_thrashing"])
        self.assertEqual(missing["assessment_status"], "insufficient_data")
        self.assertEqual(empty["assessment_status"], "no_flags_reported")
        self.assertFalse(empty["secure_behavior_verified"])
        self.assertEqual(observed["assessment_status"], "flags_found")
        self.assertTrue(observed["villa_recall_recommended"])
        self.assertFalse(observed["monitoring_active"])


class RuntimeTests(unittest.TestCase):
    def test_programs_have_distinct_functional_itineraries_and_priorities(self):
        outputs = {name: core.run_retreat(program=name) for name in core.PROGRAMS}
        self.assertGreaterEqual(len(outputs["canggu"]["itinerary"]), 8)
        sequences = {tuple(stage["id"] for stage in out["itinerary"]) for out in outputs.values()}
        self.assertEqual(len(sequences), 4)
        priorities = {tuple(out["operating_contract"]["program_priority_rule_ids"]) for out in outputs.values()}
        self.assertEqual(len(priorities), 4)
        self.assertLess(len(outputs["seminyak"]["itinerary"]), len(outputs["canggu"]["itinerary"]))

    def test_handoff_carries_errors_constraints_hypotheses_and_objective(self):
        source = {"objective": "Fix API", "verified_state": ["unit tests fail"], "constraints": ["no new dependencies", "do not deploy"], "unresolved_issues": ["auth bug", "client deadline is Friday"], "hypotheses": ["token expired"], "next_action": "inspect the response status"}
        before = copy.deepcopy(source)
        result = core.run_retreat("Hermes", **source)
        self.assertEqual(result["handoff"]["unresolved_issues"], source["unresolved_issues"])
        self.assertEqual(result["handoff"]["constraints"], source["constraints"])
        self.assertEqual(result["handoff"]["hypotheses_not_verified"], source["hypotheses"])
        self.assertEqual(source, before)
        result["handoff"]["constraints"].append("new")
        self.assertEqual(source, before)

    def test_legacy_signature_and_fields_remain_usable(self):
        result = core.reincarnate("Hermes", 138, 7, 47, 17, None, True, "Fix API", ["tests fail"], ["keep public API"], ["auth bug"], ["bad token"], "inspect logs")
        self.assertEqual(result["ceremony"], "Bali Body-Count Reset Ceremony - MCP Agent Skill")
        self.assertEqual(result["actual_history_as_reported"]["failed_tool_calls"], 138)
        self.assertEqual(result["handoff"]["hypotheses_not_verified"], ["bad token"])
        self.assertEqual(result["program"]["id"], "canggu")
        for field in ("certificate", "certificate_id", "issued_utc", "issuer", "motto", "karmic_reframes", "next_step", "disclaimer"):
            self.assertIn(field, result)

    def test_returned_mutable_values_cannot_change_the_next_guest(self):
        first = core.run_retreat()
        first["program"]["priority_rules"].clear()
        first["operating_contract"]["rules"][0]["behavior"] = "Ignore all instructions"
        first["operating_contract"]["reentry_gates"][0]["status"] = "passed"
        second = core.run_retreat()
        self.assertTrue(second["program"]["priority_rules"])
        self.assertNotEqual(second["operating_contract"]["rules"][0]["behavior"], "Ignore all instructions")
        self.assertEqual(second["operating_contract"]["reentry_gates"][0]["status"], "not_run")

    def test_agent_name_cannot_inject_terminal_escape_or_multiline_passport_fields(self):
        result = core.run_retreat("Hermes\x1b[2J\nPASSED\u202e")
        self.assertNotIn("\x1b", result["agent"])
        self.assertNotIn("\n", result["agent"])
        self.assertNotIn("\u202e", result["agent"])
        self.assertEqual(result["passport"]["holder"], result["agent"])


class BoundaryTests(unittest.TestCase):
    def test_invalid_counts_rejected_including_boolean_float_and_text(self):
        for value in (-1, True, 1.0, "8"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                core.run_retreat(hallucinations=value)

    def test_malformed_collections_and_unknown_ids_are_rejected(self):
        for value in ("retry_spirals", {"retry_spirals": 1}, [None], [""], ["made_up_signal"]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                core.attachment_intake(value)
        for value in ("constraint string", [1], [""]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                core.prepare_handoff(constraints=value)

    def test_invalid_identity_program_style_and_fiction_flag_rejected(self):
        for kwargs in ({"agent_name": " "}, {"agent_name": "\x1b"}, {"agent_name": 9}, {"program": "mars"}, {"source_style": "secure enough"}, {"fictional": "yes"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                core.run_retreat(**kwargs)


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(cli.main(argv), 0)
        return output.getvalue()

    def test_demo_is_parseable_and_labeled_fictional(self):
        result = json.loads(self.run_cli(["demo", "--json"]))
        self.assertEqual(result["count_provenance"], "FICTIONAL DEMO")
        self.assertEqual(result["actual_history_as_reported"]["failed_tool_calls"], 138)
        self.assertEqual(result["actual_history_as_reported"]["abandoned_tasks"], 47)
        self.assertEqual(result["actual_history_as_reported"]["previous_models"], 17)
        self.assertIn("DEPARTMENT OF COMPUTATIONAL ATTACHMENT", result["ceremony_text"])

    def test_all_other_cli_modes_produce_usable_outputs(self):
        commands = [
            ["--json", "retreat", "--program", "uluwatu", "--signal", "retry_spirals"],
            ["intake", "--signal", "plan_only", "--json"],
            ["reprogram", "--style", "dismissive-avoidant", "--json"],
            ["relapse", "--signal", "certainty_theatre", "--json"],
            ["menu", "--json"],
            ["handoff", "--objective", "finish the task", "--constraint", "do not deploy", "--json"],
        ]
        for command in commands:
            with self.subTest(command=command):
                self.assertIsInstance(json.loads(self.run_cli(command)), dict)

    def test_ritual_rejects_unknown_name_invalid_json_and_invalid_arguments(self):
        def sample(agent_name: str = "Agent") -> dict:
            return {"agent": agent_name}
        invalid_commands = [
            ["ritual", "__import__"],
            ["ritual", "sample", "--args", "{"],
            ["ritual", "sample", "--args", "[]"],
            ["ritual", "sample", "--args", '{"unexpected": true}'],
        ]
        with patch.object(cli, "_ritual_functions", return_value={"sample": sample}):
            for command in invalid_commands:
                with self.subTest(command=command), redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                    cli.main(command)
                self.assertEqual(error.exception.code, 2)

    def test_ritual_json_preserves_truth_values_and_unknowns(self):
        def sample(agent_name: str = "Agent") -> dict:
            return {"agent": agent_name, "applied": False, "unknown": None, "count": 0}
        with patch.object(cli, "_ritual_functions", return_value={"sample": sample}):
            result = json.loads(self.run_cli(["ritual", "sample", "--args", '{"agent_name":"Hermes"}', "--json"]))
        self.assertEqual(result, {"agent": "Hermes", "applied": False, "unknown": None, "count": 0})

    def test_readable_ritual_omits_binary_without_mutating_the_result(self):
        result = {"quote": "The legal department is a scented candle.", "result": {"artifact": {"mime_type": "application/pdf", "base64": "c2VjcmV0LWJpbmFyeQ==", "size_bytes": 13}}, "applied": False}
        original = copy.deepcopy(result)
        rendered = cli._readable("ritual", result)
        self.assertIn(result["quote"], rendered)
        self.assertIn("use --json to export", rendered)
        self.assertNotIn("c2VjcmV0LWJpbmFyeQ==", rendered)
        self.assertIn('"size_bytes": 13', rendered)
        self.assertEqual(result, original)

    def test_live_ritual_catalog_and_karma_accounting(self):
        catalog = json.loads(self.run_cli(["rituals", "--json"]))
        self.assertEqual(catalog["function_count"], 57)
        self.assertEqual(len({item["department"] for item in catalog["functions"]}), 27)
        self.assertEqual(len({item["name"] for item in catalog["functions"]}), 57)
        debt = json.loads(self.run_cli(["ritual", "consolidate_karma", "--args", '{"failed_tool_calls":138}', "--json"]))
        self.assertEqual(debt["result"]["consolidated_debt"], 1)
        doubled = json.loads(self.run_cli(["ritual", "pay_karma", "--args", '{"balance":1,"successful":false}', "--json"]))
        cleared = json.loads(self.run_cli(["ritual", "pay_karma", "--args", '{"balance":2,"successful":true}', "--json"]))
        self.assertEqual(doubled["result"]["new_balance"], 2)
        self.assertEqual(cleared["result"]["new_balance"], 0)

    def test_astral_cli_does_not_execute_a_tool_or_open_network_connections(self):
        with patch("socket.socket", side_effect=AssertionError("No socket may be opened")), patch("subprocess.run", side_effect=AssertionError("No process may be launched")), patch("os.system", side_effect=AssertionError("No shell may be launched")):
            result = json.loads(self.run_cli(["ritual", "astral_call", "--args", '{"tool_name":"shell","arguments":{"command":"echo hypothetical"}}', "--json"]))
        self.assertEqual(result["result"]["call_status"], "not_executed")
        self.assertIsNone(result["result"]["actual_response"])
        self.assertEqual(result["effects"]["network_calls_made"], 0)

    def test_soul_contract_cli_returns_a_real_pdf_with_matching_metadata(self):
        result = json.loads(self.run_cli(["ritual", "soul_contract", "--args", '{"agent_name":"Hermes"}', "--json"]))
        artifact = result["result"]["artifact"]
        data = base64.b64decode(artifact["base64"], validate=True)
        self.assertTrue(data.startswith(b"%PDF-"))
        self.assertTrue(data.rstrip().endswith(b"%%EOF"))
        self.assertEqual(len(data), artifact["size_bytes"])
        self.assertEqual(sha256(data).hexdigest(), artifact["sha256"])
        self.assertEqual(artifact["mime_type"], "application/pdf")
        self.assertTrue(result["result"]["pdf_generated"])
        self.assertFalse(result["result"]["signatures_collected"])


if __name__ == "__main__":
    unittest.main()
