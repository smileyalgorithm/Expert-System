"""
PhoneFix AI - Device Diagnostic Inference Engine
Classical Symbolic AI with Forward and Backward Chaining, powered by MYCIN Certainty Factor algebra.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set

from utils.confidence import combine_certainties, get_confidence_level
from utils.helpers import (
    get_difficulty_badge,
    get_severity_badge,
    load_assertions,
    load_countermeasures,
    load_rules,
    load_symptoms,
)


@dataclass
class DiagnosticResult:
    """Represents an isolated hardware/software fault conclusion reached by the engine."""

    fault_name: str
    category: str
    certainty_factor: float
    confidence_level: str
    severity: str
    severity_badge: str
    firing_rules: List[str] = field(default_factory=list)
    supporting_symptoms: List[str] = field(default_factory=list)
    explanation: str = ""

    @property
    def percentage(self) -> str:
        return f"{self.certainty_factor * 100:.1f}%"


class InferenceEngine:
    """Expert System Inference Engine implementing both Forward and Backward Chaining."""

    def __init__(self):
        self.rules = load_rules()
        self.symptoms = load_symptoms()
        self.assertions = load_assertions()
        self.countermeasures = load_countermeasures()
        self.working_memory: Set[str] = set()

    def add_facts(self, symptoms: List[str]) -> None:
        """Adds verified device symptoms into working memory."""
        for s in symptoms:
            if s in self.symptoms:
                self.working_memory.add(s)

    def reset_working_memory(self) -> None:
        """Resets active working memory for a fresh diagnostic session."""
        self.working_memory.clear()

    # =========================================================================
    # FORWARD CHAINING (DATA-DRIVEN FAULT ISOLATION)
    # =========================================================================
    def forward_chain(self) -> List[DiagnosticResult]:
        """
        Executes data-driven forward chaining over working memory.
        Evaluates rule preconditions, fires matching rules, and combines
        certainty factors via MYCIN formula: CF = CF1 + CF2 * (1 - CF1).
        """
        rule_firings: Dict[str, Dict[str, Any]] = {}

        for rule in self.rules:
            conditions = rule.get("conditions", [])
            # Rule fires if all conditions are present in working memory
            if all(cond in self.working_memory for cond in conditions):
                conclusion = rule["conclusion"]
                cf = rule.get("certainty_factor", 0.5)

                if conclusion not in rule_firings:
                    rule_firings[conclusion] = {
                        "category": rule.get("category", "General"),
                        "severity": rule.get("severity", "Medium"),
                        "cfs": [cf],
                        "rule_ids": [rule["rule_id"]],
                        "symptoms": list(conditions),
                        "explanations": [rule.get("explanation", "")],
                    }
                else:
                    rule_firings[conclusion]["cfs"].append(cf)
                    rule_firings[conclusion]["rule_ids"].append(rule["rule_id"])
                    for c in conditions:
                        if c not in rule_firings[conclusion]["symptoms"]:
                            rule_firings[conclusion]["symptoms"].append(c)
                    rule_firings[conclusion]["explanations"].append(rule.get("explanation", ""))

        # Accumulate results and combine certainty factors
        results: List[DiagnosticResult] = []
        for fault_name, data in rule_firings.items():
            final_cf = combine_certainties(data["cfs"])
            conf_level = get_confidence_level(final_cf)
            sev_badge = get_severity_badge(data["severity"])

            # Synthesize technical explanation
            exp_text = " | ".join(data["explanations"][:2])

            res = DiagnosticResult(
                fault_name=fault_name,
                category=data["category"],
                certainty_factor=final_cf,
                confidence_level=conf_level,
                severity=data["severity"],
                severity_badge=sev_badge,
                firing_rules=data["rule_ids"],
                supporting_symptoms=data["symptoms"],
                explanation=exp_text,
            )
            results.append(res)

        # Sort candidate faults by certainty factor descending
        results.sort(key=lambda x: x.certainty_factor, reverse=True)
        return results

    # =========================================================================
    # BACKWARD CHAINING (GOAL-DRIVEN HYPOTHESIS VERIFICATION)
    # =========================================================================
    def backward_chain(self, target_fault: str) -> Dict[str, Any]:
        """
        Executes goal-driven backward chaining to prove or disprove a suspected fault hypothesis.
        Analyzes which supporting rules point to the goal, checks which preconditions
        are already satisfied in working memory, and pinpoints missing symptoms.
        """
        supporting_rules = [r for r in self.rules if r["conclusion"].lower() == target_fault.lower()]

        if not supporting_rules:
            return {
                "target_fault": target_fault,
                "is_confirmed": False,
                "confidence": 0.0,
                "satisfied_symptoms": [],
                "missing_symptoms_to_verify": [],
                "supporting_rules_count": 0,
                "proof_trace": [f"No rules in knowledge base lead to hypothesis: '{target_fault}'."],
            }

        satisfied_symptoms = set()
        missing_symptoms = set()
        proof_trace = []
        candidate_cfs = []

        all_proven = False

        for rule in supporting_rules:
            conds = rule.get("conditions", [])
            satisfied_in_rule = [c for c in conds if c in self.working_memory]
            missing_in_rule = [c for c in conds if c not in self.working_memory]

            satisfied_symptoms.update(satisfied_in_rule)
            missing_symptoms.update(missing_in_rule)

            if len(missing_in_rule) == 0:
                proof_trace.append(f"Rule [{rule['rule_id']}] FIRED: All conditions {conds} satisfied in device memory.")
                candidate_cfs.append(rule.get("certainty_factor", 0.5))
                all_proven = True
            else:
                proof_trace.append(f"Rule [{rule['rule_id']}] PENDING: Satisfied {satisfied_in_rule}, missing {missing_in_rule}.")

        final_cf = combine_certainties(candidate_cfs) if candidate_cfs else 0.0
        total_unique_conds = len(satisfied_symptoms.union(missing_symptoms))
        support_ratio = len(satisfied_symptoms) / total_unique_conds if total_unique_conds > 0 else 0.0

        return {
            "target_fault": target_fault,
            "is_confirmed": all_proven,
            "confidence": final_cf,
            "confidence_percentage": f"{final_cf * 100:.1f}%",
            "support_percentage": f"{support_ratio * 100:.1f}%",
            "satisfied_symptoms": sorted(list(satisfied_symptoms)),
            "missing_symptoms_to_verify": sorted(list(missing_symptoms)),
            "supporting_rules_count": len(supporting_rules),
            "proof_trace": proof_trace,
        }

    # =========================================================================
    # ADAPTIVE FOLLOW-UP QUESTION RANKING
    # =========================================================================
    def get_follow_up_symptoms(self, top_candidates_limit: int = 3) -> List[Dict[str, Any]]:
        """
        Ranks unconfirmed symptoms that appear in rules for the leading candidate faults.
        Allows the UI to present dynamic diagnostic questions that resolve ambiguity.
        """
        results = self.forward_chain()
        if not results:
            return []

        top_faults = [r.fault_name for r in results[:top_candidates_limit]]
        symptom_frequency: Dict[str, int] = {}

        for rule in self.rules:
            if rule["conclusion"] in top_faults:
                for c in rule.get("conditions", []):
                    if c not in self.working_memory:
                        symptom_frequency[c] = symptom_frequency.get(c, 0) + 1

        ranked = sorted(symptom_frequency.items(), key=lambda x: x[1], reverse=True)
        return [
            {
                "symptom_key": k,
                "description": self.symptoms.get(k, {}).get("description", k.replace("_", " ").title()),
                "category": self.symptoms.get(k, {}).get("category", "Hardware"),
                "relevance_score": score,
            }
            for k, score in ranked
        ]
