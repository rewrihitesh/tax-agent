"""Deterministic rule helpers for the tax-agent backend."""

from backend.tax_agent.itr1_eligibility import (
    EligibilityEvaluation,
    EligibilityFacts,
    EligibilityOutcome,
    Severity,
    ValidationCategory,
    ValidationResult,
    evaluate_itr1_eligibility,
)

__all__ = [
    "EligibilityEvaluation",
    "EligibilityFacts",
    "EligibilityOutcome",
    "Severity",
    "ValidationCategory",
    "ValidationResult",
    "evaluate_itr1_eligibility",
]