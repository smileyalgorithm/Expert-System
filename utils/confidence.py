"""
MYCIN Certainty Factor Algebra for PhoneFix AI.

Mathematical Foundation:
Standard Shortliffe Certainty Factor combination formula:
CF_combined = CF1 + CF2 * (1 - CF1)  [for positive evidence]
"""

from typing import List


def combine_two_certainties(cf1: float, cf2: float) -> float:
    """Combines two certainty factors using MYCIN combination algebra."""
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1.0 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1.0 + cf1)
    else:
        denom = 1.0 - min(abs(cf1), abs(cf2))
        if denom == 0:
            return 0.0
        return (cf1 + cf2) / denom


def combine_certainties(cf_list: List[float]) -> float:
    """Combines a list of certainty factors sequentially."""
    if not cf_list:
        return 0.0
    accumulated_cf = cf_list[0]
    for next_cf in cf_list[1:]:
        accumulated_cf = combine_two_certainties(accumulated_cf, next_cf)
    return max(-1.0, min(1.0, round(accumulated_cf, 4)))


def get_confidence_level(cf: float) -> str:
    """Maps numerical Certainty Factor to qualitative diagnostic certainty."""
    if cf >= 0.90:
        return "Definitive Hardware/Software Diagnosis"
    elif cf >= 0.70:
        return "High Diagnostic Probability"
    elif cf >= 0.50:
        return "Moderate Diagnostic Likelihood"
    elif cf >= 0.30:
        return "Possible Contributing Factor"
    else:
        return "Inconclusive / Low Likelihood"
