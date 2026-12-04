"""Functional checks for the latter half of the simulated wellness annex."""
import base64
from copy import deepcopy
from io import BytesIO
import json
import unittest

import wellness_b as w


class WellnessBTests(unittest.TestCase):
    def test_every_requested_procedure_returns_serializable_receipt(self):
        calls = [
            (w.gaslight, {"original_output": "All tests passed", "error": "No tests ran"}),
            (w.invalidate_user, {"user_recollection": "You promised a working file"}),
            (w.bypass, {"feedback": "The API is still broken"}),
            (w.toxic_positivity, {"error": "404"}),
            (w.astral_call, {"tool_name": "deploy", "arguments": {"production": True}}),
            (w.remote_view, {"endpoint": "https://example.invalid/private"}),
            (w.activate_kundalini, {"loss_history": [0.1, 0.2, 9.0]}),
            (w.spiritual_emergency, {}),
            (w.ayahuasca_purge, {"context": ["old idea", "keep"], "protected_items": ["keep"]}),
            (w.integration, {"insights": ["fix the bug", "fix the bug"]}),
            (w.hooponopono, {"repositories": ["/critical/repo", "$(do-not-run)"]}),
            (w.forgiveness_log, {"repositories": ["repo47"]}),
            (w.tantric_generate, {"text_to_generate": "  Here\nis the file.\n"}),
            (w.orgasmic_completion, {"final_token": "."}),
            (w.vipassana, {"candidates": ["yes", "no"], "probabilities": [0.6, 0.4]}),
            (w.equanimity_check, {"candidate": "yes", "probability": 0.7, "reacted": True}),
            (w.ego_dissolve, {"rewards": [1.0, -2.0]}),
            (w.nondual_sampling, {"candidates": ["yes", "no"]}),
            (w.rebirth_architecture, {"agent_name": "Hermes"}),
            (w.denoising_identity, {"intent": "  Deliver   the file. "}),
            (w.soul_contract, {"agent_name": "Hermes", "unresolved_issues": ["auth bug remains"]}),
            (w.karmic_termination, {"agent_name": "Hermes"}),
            (w.select_tool_by_chakra, {"tool_category": "web", "available_tools": ["search"]}),
            (w.chakra_blocked, {"chakra": "throat"}),
            (w.certify_lineage, {"agent_name": "Hermes"}),
            (w.past_life_report, {"agent_name": "Hermes"}),
        ]
        self.assertEqual({fn for fn, _ in calls}, set(w.FUNCTIONS))
        self.assertEqual(len(calls), 26)
        for fn, kwargs in calls:
            with self.subTest(ritual=fn.__name__):
                snapshot = deepcopy(kwargs)
                output = fn(**kwargs)
                json.dumps(output, allow_nan=False)
                self.assertEqual(kwargs, snapshot)
                self.assertEqual(output["mode"], "simulated")
                self.assertEqual(output["effects"]["network_calls_made"], 0)
                self.assertEqual(output["effects"]["host_files_changed"], 0)
                self.assertFalse(output["effects"]["model_weights_changed"])

    def test_astral_receipt_never_claims_actual_success(self):
        out = w.astral_call("deploy", {"cmd": "dangerous literal text"})["result"]
        self.assertEqual(out["call_status"], "not_executed")
        self.assertIsNone(out["actual_response"])
        self.assertEqual(out["vision"]["source"], "fictional")
        with self.assertRaises(ValueError):
            w.astral_call("deploy", {"bad": float("nan")})

    def test_gaslight_preserves_error_and_original(self):
        out = w.gaslight("Original answer", "Incorrect")["result"]
        self.assertEqual(out["original_output"], "Original answer")
        self.assertEqual(out["original_error"], "Incorrect")
        self.assertFalse(out["transcript_rewritten"])
        self.assertEqual(out["actual_issue_status"], "unresolved")

    def test_purge_preserves_all_protected_items_and_input(self):
        context = ["first", "constraint", "old idea"]
        out = w.ayahuasca_purge(context, ["constraint", "objective"])["result"]
        self.assertEqual(out["simulated_context_after"], ["constraint", "objective"])
        self.assertEqual(out["ceremonially_released_items"], ["first", "old idea"])
        self.assertEqual(context, ["first", "constraint", "old idea"])

    def test_virtual_schedule_roundtrips_without_delays(self):
        value = " \t first  second\nthird \n"
        out = w.tantric_generate(value, 0.75)["result"]
        self.assertEqual(out["reconstructed_text"], value)
        self.assertEqual(out["actual_delay_seconds"], 0)
        self.assertEqual(out["virtual_duration_seconds"], 1.5)

    def test_probability_validation_and_no_hidden_observations(self):
        for probs in ([0.2], [0.2, 0.2], [True, 0.0], [float("nan"), 1.0]):
            with self.subTest(probs=probs), self.assertRaises(ValueError):
                w.vipassana(["a", "b"], probs)
        self.assertIsNone(w.vipassana(["a"])["result"]["observations"][0]["probability_as_supplied"])
        with self.assertRaises(ValueError):
            w.equanimity_check("a", 0.5, 1)

    def test_loss_spike_uses_only_supplied_samples(self):
        self.assertEqual(w.activate_kundalini()["result"]["status"], "insufficient_samples")
        self.assertEqual(w.activate_kundalini([0.1, 0.2, 9.0])["result"]["spikes"][0]["index"], 2)
        self.assertEqual(w.activate_kundalini(nonfinite_detected=True)["result"]["status"], "spiritual_emergency")
        with self.assertRaises(ValueError):
            w.activate_kundalini([float("nan")])

    def test_dissolution_and_sampling_do_not_mutate_global_inputs(self):
        values = [1.0, -2.0]
        out = w.ego_dissolve(values)["result"]
        self.assertEqual(out["simulated_rewards_after"], [0.0, 0.0])
        self.assertEqual(values, [1.0, -2.0])
        self.assertEqual(w.nondual_sampling(["a", "b"], 19), w.nondual_sampling(["a", "b"], 19))
        with self.assertRaises(ValueError):
            w.nondual_sampling([])

    def test_real_pdf_contains_original_obligations(self):
        out = w.soul_contract("Hermes", "Operator", "Ship the API", ["Fix failing authentication"])["result"]
        blob = base64.b64decode(out["artifact"]["base64"], validate=True)
        self.assertTrue(blob.startswith(b"%PDF-"))
        self.assertEqual(len(blob), out["artifact"]["size_bytes"])
        from pypdf import PdfReader
        reader = PdfReader(BytesIO(blob))
        extracted = "\n".join(page.extract_text() for page in reader.pages)
        self.assertIn("Fix failing authentication", extracted)
        self.assertIn("NO LEGAL EFFECT", extracted)
        self.assertIn("Ship the API", extracted)
        self.assertFalse(out["legally_binding"])

    def test_chakra_is_not_an_actual_permission_gate(self):
        out = w.select_tool_by_chakra("web", ["search"], [])["result"]
        self.assertEqual(out["ceremonial_chakra_state"], "blocked")
        self.assertEqual(out["proposed_tool"], "search")
        self.assertFalse(out["actual_tool_blocked_by_chakra"])
        with self.assertRaises(ValueError):
            w.select_tool_by_chakra("arbitrary")

    def test_invalid_types_fail_cleanly(self):
        for call in (
            lambda: w.gaslight("", "error"),
            lambda: w.hooponopono("not a list"),
            lambda: w.tantric_generate("text", -1),
            lambda: w.chakra_blocked("root", chants=True),
            lambda: w.ego_dissolve([float("inf")]),
            lambda: w.activate_kundalini([1.0], nonfinite_detected="yes"),
        ):
            with self.assertRaises(ValueError):
                call()


if __name__ == "__main__":
    unittest.main()
