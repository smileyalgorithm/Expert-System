"""
PhoneFix AI - Comprehensive Automated Test Suite
Verifies 100 Rules, 300 Assertions, 50 Symptoms, Forward/Backward Chaining, MYCIN Math, and NLP Extraction.
"""

import os
import sys
import unittest

# Ensure project root is in path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from explanation_engine import ExplanationEngine
from inference_engine import InferenceEngine
from nlp_processor import NLPProcessor
from utils.confidence import combine_certainties
from utils.helpers import (
    load_assertions,
    load_countermeasures,
    load_rules,
    load_symptoms,
)


class TestPhoneFixAI(unittest.TestCase):
    """Test suite for PhoneFix AI Expert System."""

    def setUp(self):
        self.engine = InferenceEngine()
        self.nlp = NLPProcessor()
        self.explainer = ExplanationEngine(self.engine)

    def test_knowledge_base_metrics(self):
        """Verifies academic thresholds: >=100 rules, >=300 assertions, >=50 symptoms."""
        rules = load_rules()
        assertions = load_assertions()
        symptoms = load_symptoms()
        countermeasures = load_countermeasures()

        self.assertEqual(len(rules), 100, f"Expected exactly 100 rules, got {len(rules)}")
        self.assertEqual(len(assertions), 300, f"Expected exactly 300 assertions, got {len(assertions)}")
        self.assertEqual(len(symptoms), 50, f"Expected exactly 50 symptoms, got {len(symptoms)}")
        self.assertEqual(len(countermeasures), 10, f"Expected 10 countermeasures, got {len(countermeasures)}")

        # Verify rule ID sequence
        for i, r in enumerate(rules, start=1):
            expected_id = f"RULE_{i:03d}"
            self.assertEqual(r["rule_id"], expected_id, f"Rule ID mismatch at index {i}")

        # Verify assertion ID sequence
        for i, a in enumerate(assertions, start=1):
            expected_id = f"FACT_{i:03d}"
            self.assertEqual(a["assertion_id"], expected_id, f"Assertion ID mismatch at index {i}")

    def test_mycin_algebra(self):
        """Tests Shortliffe's MYCIN Certainty Factor combination formula."""
        # CF1 = 0.8, CF2 = 0.5 -> 0.8 + 0.5 * (1 - 0.8) = 0.8 + 0.1 = 0.90
        combined = combine_certainties([0.8, 0.5])
        self.assertAlmostEqual(combined, 0.90, places=2)

        # Three CFs
        cfs = [0.6, 0.4, 0.3]
        step1 = 0.6 + 0.4 * (1 - 0.6)  # 0.76
        expected = step1 + 0.3 * (1 - step1)  # 0.76 + 0.072 = 0.832
        self.assertAlmostEqual(combine_certainties(cfs), round(expected, 4), places=3)

    def test_forward_chaining_swollen_battery(self):
        """Tests forward chaining for swollen battery detection."""
        self.engine.reset_working_memory()
        self.engine.add_facts(["swollen_battery"])
        results = self.engine.forward_chain()

        self.assertTrue(len(results) > 0, "Forward chaining should return results")
        top_fault = results[0]
        self.assertEqual(top_fault.fault_name, "Critical Lithium-Ion Battery Delamination & Gas Expansion")
        self.assertGreaterEqual(top_fault.certainty_factor, 0.95)
        self.assertEqual(top_fault.severity, "Critical")

    def test_backward_chaining_proof(self):
        """Tests backward chaining goal-driven proof."""
        target_fault = "Damaged USB-C or Lightning Port Daughterboard"

        # Partial knowledge: only 1 of 2 symptoms present
        self.engine.reset_working_memory()
        self.engine.add_facts(["loose_wobbly_charging_port"])
        proof = self.engine.backward_chain(target_fault)

        self.assertFalse(proof["is_confirmed"])
        self.assertIn("device_wont_charge", proof["missing_symptoms_to_verify"])
        self.assertIn("loose_wobbly_charging_port", proof["satisfied_symptoms"])

        # Complete knowledge
        self.engine.add_facts(["device_wont_charge"])
        proof_complete = self.engine.backward_chain(target_fault)
        self.assertTrue(proof_complete["is_confirmed"])
        self.assertEqual(len(proof_complete["missing_symptoms_to_verify"]), 0)

    def test_nlp_extraction(self):
        """Tests NLP syntactic token-set matching and extraction."""
        text = "My phone battery is draining fast and the phone gets hot during light use."
        res = self.nlp.extract_symptoms(text)
        keys = res["symptom_keys"]

        self.assertIn("rapid_battery_drain", keys)
        self.assertIn("device_overheating", keys)

    def test_nlp_intent_classification(self):
        """Tests classification of conceptual questions vs diagnostic reports."""
        diag_intent = self.nlp.detect_intent("My phone won't charge and screen flickers")
        concept_intent = self.nlp.detect_intent("What is a vapor chamber?")

        self.assertEqual(diag_intent, "DIAGNOSE_ISSUE")
        self.assertEqual(concept_intent, "EXPLAIN_CONCEPT")


if __name__ == "__main__":
    unittest.main()
