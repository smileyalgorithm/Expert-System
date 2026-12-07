"""
PhoneFix AI - Explanation Facility
Generates transparent WHY and HOW explanations with mathematical certainty justifications
and formatted repair work-orders.
"""

from typing import Any, Dict, List

from inference_engine import DiagnosticResult, InferenceEngine
from utils.helpers import get_difficulty_badge, get_severity_badge, load_countermeasures


class ExplanationEngine:
    """Generates transparent, auditable diagnostic explanations."""

    def __init__(self, inference_engine: InferenceEngine):
        self.engine = inference_engine
        self.countermeasures = load_countermeasures()

    def explain_diagnosis(self, result: DiagnosticResult) -> Dict[str, Any]:
        """Generates comprehensive breakdown explaining WHY a diagnosis was reached."""
        playbook = self.countermeasures.get(result.category, {})
        tools = playbook.get("tools_required", ["Precision Screwdriver", "Plastic Spudger", "Multimeter"])
        safety = playbook.get("safety_warning", "Exercise caution around electrical and lithium battery components.")
        steps = playbook.get("steps", ["Inspect hardware components under magnification.", "Test circuit continuity with multimeter."])

        # Mathematical Certainty Rationale
        if len(result.firing_rules) > 1:
            math_desc = (
                f"Multi-Rule Corroboration: Fired {len(result.firing_rules)} distinct rules ({', '.join(result.firing_rules)}). "
                f"Individual certainty values were combined using Shortliffe's MYCIN algebra: CF_combined = CF1 + CF2 * (1 - CF1), "
                f"increasing overall diagnostic confidence to {result.percentage}."
            )
        else:
            rule_id = result.firing_rules[0] if result.firing_rules else "RULE_BASE"
            math_desc = (
                f"Single Rule Evaluation: Triggered by [{rule_id}] based on direct observation of {len(result.supporting_symptoms)} "
                f"confirmed hardware/software symptoms with baseline rule weight {result.percentage}."
            )

        return {
            "fault_name": result.fault_name,
            "category": result.category,
            "certainty_factor": result.certainty_factor,
            "percentage": result.percentage,
            "confidence_level": result.confidence_level,
            "severity": result.severity,
            "severity_badge": result.severity_badge,
            "firing_rules": result.firing_rules,
            "supporting_symptoms": result.supporting_symptoms,
            "mechanical_rationale": result.explanation,
            "mathematical_rationale": math_desc,
            "tools_required": tools,
            "safety_warning": safety,
            "remediation_steps": steps,
        }

    def explain_rule_firing(self, rule_id: str) -> Dict[str, Any]:
        """Explains HOW a specific production rule fired or why it failed."""
        target_rule = next((r for r in self.engine.rules if r["rule_id"] == rule_id), None)
        if not target_rule:
            return {"error": f"Rule [{rule_id}] not found in knowledge base."}

        conditions = target_rule.get("conditions", [])
        satisfied = [c for c in conditions if c in self.engine.working_memory]
        missing = [c for c in conditions if c not in self.engine.working_memory]
        has_fired = len(missing) == 0

        return {
            "rule_id": rule_id,
            "conclusion": target_rule["conclusion"],
            "category": target_rule["category"],
            "base_certainty": target_rule["certainty_factor"],
            "status": "FIRED (Active in Diagnosis)" if has_fired else "INACTIVE (Preconditions Unmet)",
            "satisfied_conditions": satisfied,
            "missing_conditions": missing,
            "explanation": target_rule.get("explanation", ""),
        }

    def format_explanation_markdown(self, exp_data: Dict[str, Any]) -> str:
        """Formats the explanation payload into a clean, professional repair work order."""
        symptoms_str = "\n".join([f"- `[SYMPTOM_PRESENT]` **{s.replace('_', ' ').title()}**" for s in exp_data["supporting_symptoms"]])
        rules_str = ", ".join([f"`{r}`" for r in exp_data["firing_rules"]])
        tools_str = ", ".join(exp_data["tools_required"])
        steps_str = "\n".join([f"{step}" for step in exp_data["remediation_steps"]])

        md = f"""
### 🛠️ Hardware Diagnostic Work Order & Remediation Dossier

**Target Failure:** `{exp_data['fault_name']}`  
**Hardware Subsystem:** `{exp_data['category']}` | **Certainty:** `{exp_data['percentage']}` ({exp_data['confidence_level']})  
**Urgency Tier:** {exp_data['severity_badge']}

---

#### 1. Rationale ("WHY" This Diagnosis Was Reached)
{exp_data['mechanical_rationale']}

#### 2. Evidence in Working Memory
{symptoms_str}

#### 3. Mathematical Certainty Deduction (MYCIN Algebra)
- **Firing Rule(s):** {rules_str}
- **Calculated Certainty:** `{exp_data['percentage']}`
- **Deductive Formula:** {exp_data['mathematical_rationale']}

---

#### 4. Workshop Remediation & Repair Protocol
> ⚠️ **SAFETY WARNING:** {exp_data['safety_warning']}

**Required Repair Tools:**  
`{tools_str}`

**Standard Service Procedure:**
{steps_str}
"""
        return md
