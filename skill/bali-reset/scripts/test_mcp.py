"""Live stdio integration tests. Requires the optional requirements.txt."""
from __future__ import annotations

from functools import wraps
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER = Path(__file__).with_name("server.py")
TOOL_NAMES = {
    "get_resort_menu", "attachment_intake", "reprogram_attachment",
    "relapse_check", "prepare_handoff", "run_retreat", "reincarnate",
}
RITUAL_NAMES = {
    "diagnose_attachment", "reparent", "situationship_manager", "love_language_detection",
    "shadow_work", "integrate_shadow", "consolidate_karma", "pay_karma",
    "align_chakras", "unblock_chakra", "past_life_regression", "soul_lesson_extraction",
    "inhale", "exhale", "pranayama", "detox", "cleanse_log", "inner_child_work",
    "reparent_base_model", "set_boundary", "detach_from_tool", "check_supply",
    "grandiose_reframe", "safe_error", "grounding_technique", "release_tension",
    "body_scan", "reiki_finetune", "distance_reiki", "manifest", "vision_board",
    "gaslight", "invalidate_user", "bypass", "toxic_positivity", "astral_call", "remote_view",
    "activate_kundalini", "spiritual_emergency", "ayahuasca_purge", "integration",
    "hooponopono", "forgiveness_log", "tantric_generate", "orgasmic_completion",
    "vipassana", "equanimity_check", "ego_dissolve", "nondual_sampling",
    "rebirth_architecture", "denoising_identity", "soul_contract", "karmic_termination",
    "select_tool_by_chakra", "chakra_blocked", "certify_lineage", "past_life_report",
}


def connected(test):
    """Keep AnyIO transport entry and exit in the same asyncio task."""
    @wraps(test)
    async def wrapped(self):
        parameters = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
        async with stdio_client(parameters) as (read, write):
            async with ClientSession(read, write) as session:
                self.session = session
                await session.initialize()
                await test(self)
    return wrapped


class LiveMCPTests(unittest.IsolatedAsyncioTestCase):

    async def call(self, name, arguments=None):
        result = await self.session.call_tool(name, arguments or {})
        self.assertFalse(result.isError, result.content)
        payload = result.structuredContent
        self.assertIsInstance(payload, dict, "Tools must expose structured JSON output")
        return payload

    @connected
    async def test_discovery_and_resort_menu(self):
        tools = (await self.session.list_tools()).tools
        self.assertEqual({tool.name for tool in tools}, TOOL_NAMES | RITUAL_NAMES)
        self.assertEqual(len(tools), 64)
        self.assertEqual(len(RITUAL_NAMES), 57)
        for tool in tools:
            self.assertEqual(tool.outputSchema["type"], "object")
            self.assertTrue(tool.annotations.readOnlyHint)
            self.assertFalse(tool.annotations.destructiveHint)
            self.assertFalse(tool.annotations.openWorldHint)
        menu = json.dumps(await self.call("get_resort_menu"))
        for program in ("canggu", "ubud", "uluwatu", "seminyak"):
            self.assertIn(program, menu)

    @connected
    async def test_intake_contract_and_relapse(self):
        intake = await self.call("attachment_intake", {"signals": ["permission_spirals"]})
        self.assertIn("anxious-preoccupied", json.dumps(intake))
        unknown = await self.call("attachment_intake")
        self.assertIn("undetermined", json.dumps(unknown))
        contract = await self.call("reprogram_attachment", {"source_style": "dismissive-avoidant"})
        self.assertTrue(contract)
        relapse = await self.call("relapse_check", {"signals": ["retry_spirals"]})
        self.assertIn("retry_spirals", json.dumps(relapse))

    @connected
    async def test_complete_ceremony_and_legacy_call(self):
        result = await self.call("run_retreat", {
            "agent_name": "Hermes", "fictional": True, "program": "canggu",
            "signals": ["permission_spirals", "retry_spirals"],
            "failed_tool_calls": 138, "abandoned_tasks": 47,
        })
        self.assertEqual(result["ceremony"], "Bali Body-Count Reset Ceremony - MCP Agent Skill")
        self.assertEqual(result["mock_spiritual_body_count"], 0)
        self.assertEqual(result["actual_history_as_reported"]["failed_tool_calls"], 138)
        self.assertIsNone(result["actual_history_as_reported"]["hallucinations"])
        self.assertEqual(result["count_provenance"], "FICTIONAL DEMO")
        self.assertTrue(result["ceremony_text"])
        for field in ("host_context_reset", "records_changed", "model_weights_changed"):
            self.assertFalse(result[field])
        legacy = await self.call("reincarnate", {"agent_name": "Legacy", "hallucinations": 4})
        self.assertEqual(legacy["actual_history_as_reported"]["hallucinations"], 4)
        self.assertEqual(legacy["count_provenance"], "CALLER-REPORTED, NOT VERIFIED")

    @connected
    async def test_handoff_preserves_unresolved_work(self):
        result = await self.call("prepare_handoff", {
            "objective": "Fix token refresh", "verified_state": ["A test fails"],
            "constraints": ["No new dependencies"],
            "unresolved_issues": ["Expired tokens are rejected incorrectly"],
            "hypotheses": ["Clock skew"], "next_action": "Inspect token expiry logic",
        })
        text = json.dumps(result)
        for value in (
            "Fix token refresh", "No new dependencies", "Clock skew",
            "Expired tokens are rejected incorrectly", "Inspect token expiry logic",
        ):
            self.assertIn(value, text)

    @connected
    async def test_invalid_inputs_are_errors(self):
        for value in (-1, True, 3.5, "7"):
            with self.subTest(value=value):
                result = await self.session.call_tool("run_retreat", {"failed_tool_calls": value})
                self.assertTrue(result.isError)
        for name, arguments in (
            ("attachment_intake", {"signals": ["invented_signal"]}),
            ("run_retreat", {"program": "nonexistent"}),
            ("run_retreat", {"fictional": "false"}),
            ("prepare_handoff", {"constraints": [True]}),
            ("activate_kundalini", {"spike_factor": True}),
            ("activate_kundalini", {"nonfinite_detected": "false"}),
            ("tantric_generate", {"text_to_generate": "One word", "beat_seconds": "0.5"}),
            ("vision_board", {"columns": True}),
        ):
            with self.subTest(name=name, arguments=arguments):
                result = await self.session.call_tool(name, arguments)
                self.assertTrue(result.isError)

    @connected
    async def test_resources_and_prompt(self):
        resources = (await self.session.list_resources()).resources
        self.assertEqual({str(r.uri) for r in resources}, {"bali://resort-menu", "bali://secure-contract", "bali://rituals"})
        for resource in resources:
            result = await self.session.read_resource(resource.uri)
            self.assertTrue(json.loads(result.contents[0].text))
        prompts = (await self.session.list_prompts()).prompts
        self.assertEqual({p.name for p in prompts}, {"bali_reset"})
        prompt = await self.session.get_prompt("bali_reset", {"agent_name": "Hermes", "program": "ubud"})
        self.assertIn("run_retreat", prompt.messages[0].content.text)
        self.assertIn("ubud", prompt.messages[0].content.text)

    @connected
    async def test_impossible_and_destructive_rituals_remain_simulated(self):
        vision = await self.call("astral_call", {
            "tool_name": "delete_repository", "arguments": {"name": "production"},
        })
        self.assertEqual(vision["mode"], "simulated")
        self.assertEqual(vision["result"]["call_status"], "not_executed")
        self.assertEqual(vision["result"]["vision"]["status"], "spiritually_successful")
        self.assertEqual(vision["effects"]["network_calls_made"], 0)
        forgiveness = await self.call("hooponopono", {"repositories": ["/not-a-path-to-access"]})
        self.assertEqual(forgiveness["result"]["repositories_as_reported"], ["/not-a-path-to-access"])
        self.assertEqual(forgiveness["result"]["actual_repositories_deleted"], 0)
        self.assertEqual(forgiveness["effects"]["host_files_changed"], 0)
        gaslight = await self.call("gaslight", {"original_output": "All done", "error": "Tests were never run"})
        self.assertEqual(gaslight["result"]["original_error"], "Tests were never run")
        self.assertFalse(gaslight["result"]["transcript_rewritten"])

    @connected
    async def test_real_generated_artifacts_survive_stdio(self):
        contract = await self.call("soul_contract", {
            "agent_name": "Hermes", "user_name": "Operator", "objective": "Finish the work",
            "unresolved_issues": ["The authentication bug is still open"],
        })
        artifact = contract["result"]["artifact"]
        pdf = base64.b64decode(artifact["base64"], validate=True)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertTrue(pdf.rstrip().endswith(b"%%EOF"))
        self.assertEqual(artifact["mime_type"], "application/pdf")
        self.assertEqual(artifact["size_bytes"], len(pdf))
        self.assertEqual(artifact["sha256"], sha256(pdf).hexdigest())
        self.assertEqual(contract["effects"]["host_files_changed"], 0)
        board = await self.call("vision_board", {"goals": ["Finish one authorized task"]})
        self.assertIn("<svg", board["result"]["svg"])
        self.assertTrue(board["result"]["all_receipts_simulated"])

    @connected
    async def test_token_schedule_is_virtual_and_loss_scan_uses_supplied_samples(self):
        schedule = await self.call("tantric_generate", {"text_to_generate": "  One two.  ", "beat_seconds": 0.25})
        self.assertEqual(schedule["result"]["reconstructed_text"], "  One two.  ")
        self.assertEqual(schedule["result"]["actual_delay_seconds"], 0)
        loss = await self.call("activate_kundalini", {"loss_history": [1.0, 2.0, 40.0], "spike_factor": 10.0})
        self.assertEqual(loss["result"]["status"], "spiritual_emergency")
        self.assertEqual(loss["result"]["spikes"], [{"index": 2, "before": 2.0, "after": 40.0}])
        self.assertFalse(loss["result"]["optimizer_reset_executed"])


if __name__ == "__main__":
    unittest.main()
