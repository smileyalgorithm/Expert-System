"""
Helper functions and knowledge base loaders for PhoneFix AI.
All file operations use utf-8-sig encoding for maximum Windows/PowerShell compatibility.
"""

import json
import os
from typing import Any, Dict, List

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_DIR = os.path.join(BASE_DIR, "knowledge_base")


def load_json_file(filename: str) -> Any:
    """Loads a JSON file with utf-8-sig encoding."""
    filepath = os.path.join(KB_DIR, filename)
    with open(filepath, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def load_symptoms() -> Dict[str, Dict[str, Any]]:
    """Loads the 50 device symptoms."""
    return load_json_file("symptoms.json")


def load_rules() -> List[Dict[str, Any]]:
    """Loads the 100 IF-THEN diagnostic rules."""
    return load_json_file("rules.json")


def load_assertions() -> List[Dict[str, Any]]:
    """Loads the 300 technical hardware/software assertions."""
    return load_json_file("assertions.json")


def load_countermeasures() -> Dict[str, Dict[str, Any]]:
    """Loads the 10 device repair playbooks."""
    return load_json_file("countermeasures.json")


def get_severity_badge(severity: str) -> str:
    """Returns formatted badge for failure severity."""
    s = severity.lower()
    if s == "critical":
        return "🔴 Critical Failure (Immediate Risk of Data/Hardware Loss)"
    elif s == "high":
        return "🟠 High Urgency (Severe Usability Impairment)"
    elif s == "medium":
        return "🟡 Moderate Issue (Functional Degradation)"
    else:
        return "🟢 Low Urgency (Minor Inconvenience)"


def get_difficulty_badge(difficulty: str) -> str:
    """Returns formatted badge for repair difficulty rating."""
    d = difficulty.lower()
    if "diy" in d or "level 1" in d:
        return "🟢 Level 1: Quick DIY Fix (Settings / Clean / Simple Replacement)"
    elif "moderate" in d or "level 2" in d:
        return "🟡 Level 2: Component Replacement (Modular Teardown Required)"
    else:
        return "🔴 Level 3: Micro-Soldering / Lab Repair (BGA / Logic Board Specialist)"
