"""AY 2026-27 ITR-1 eligibility evaluator.

This module implements only the first approved slice: deterministic eligibility
checks over normalized, source-aware facts. It intentionally does not parse
source documents, calculate tax, compare regimes, or generate filing packages.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping


SUPPORTED_ASSESSMENT_YEAR = "AY 2026-27"
SUPPORTED_ASSESSMENT_YEARS = (SUPPORTED_ASSESSMENT_YEAR,)

TOTAL_INCOME_LIMIT_EXCLUDING_112A_LTCG = 5_000_000
SECTION_112A_LTCG_LIMIT = 125_000
AGRICULTURAL_INCOME_LIMIT = 5_000
HOUSE_PROPERTY_LIMIT = 2


class EligibilityOutcome(str, Enum):
    """Canonical evaluator outcomes for the first implementation slice."""

    ALLOW_ITR1 = "allow_itr1"
    BLOCK_ITR1 = "block_itr1"
    ROUTE_OUT_OF_PHASE1 = "route_out_of_phase1"
    NEEDS_MORE_INFORMATION = "needs_more_information"
    UNSUPPORTED_ASSESSMENT_YEAR = "unsupported_assessment_year"


class ValidationCategory(str, Enum):
    """Canonical validation categories for Phase 1."""

    ERROR = "error"
    WARNING = "warning"
    MISSING_INFORMATION = "missing_information"
    ASSUMPTION = "assumption"
    RECOMMENDATION = "recommendation"
    INFORMATION = "information"
    UNSUPPORTED = "unsupported"


class Severity(str, Enum):
    """Validation severity levels."""

    BLOCKING = "blocking"
    REVIEW_REQUIRED = "review_required"
    ADVISORY = "advisory"
    TRACE = "trace"


@dataclass(frozen=True)
class ValidationResult:
    """A deterministic validation result with source context."""

    validation_id: str
    category: ValidationCategory
    severity: Severity
    rule_id: str
    field_path: str
    message: str
    source_refs: tuple[str, ...] = ()
    remediation: str = ""
    review_status: str = "unresolved"


@dataclass(frozen=True)
class EligibilityEvaluation:
    """Result of running the AY 2026-27 ITR-1 eligibility evaluator."""

    outcome: EligibilityOutcome
    validations: tuple[ValidationResult, ...]

    @property
    def blocking_rule_ids(self) -> tuple[str, ...]:
        return tuple(
            result.rule_id
            for result in self.validations
            if result.severity is Severity.BLOCKING
            and result.category is not ValidationCategory.MISSING_INFORMATION
        )

    @property
    def missing_field_paths(self) -> tuple[str, ...]:
        return tuple(
            result.field_path
            for result in self.validations
            if result.category is ValidationCategory.MISSING_INFORMATION
        )

    @property
    def warning_ids(self) -> tuple[str, ...]:
        return tuple(
            result.rule_id
            for result in self.validations
            if result.category is ValidationCategory.WARNING
        )


@dataclass(frozen=True)
class EligibilityFacts:
    """Normalized facts consumed by the first eligibility evaluator.

    Use ``None`` for unknown values. The evaluator reports missing information
    instead of silently treating unknown facts as false.
    """

    assessment_year: str | None
    residential_status: str | None
    total_income_excluding_112a_ltcg: int | None
    house_property_count: int | None
    section_112a_ltcg: int | None
    agricultural_income: int | None
    has_business_or_profession_income: bool | None
    has_short_term_capital_gains: bool | None
    has_lottery_winnings: bool | None
    has_racehorse_income: bool | None
    has_special_rate_115bbda_or_115bbe_income: bool | None
    has_retirement_benefit_account_income_or_relief: bool | None
    has_section_5a_apportionment: bool | None
    is_company_director: bool | None
    held_unlisted_equity_shares: bool | None
    has_foreign_assets_or_financial_interest: bool | None
    has_foreign_signing_authority: bool | None
    has_foreign_source_income: bool | None
    has_tds_194n: bool | None
    has_deferred_esop_tax: bool | None
    has_brought_forward_or_carry_forward_loss: bool | None
    has_vda_income_or_transfer: bool | None
    source_refs: Mapping[str, tuple[str, ...]] = field(default_factory=dict)


@dataclass(frozen=True)
class _BooleanRule:
    field_name: str
    rule_id: str
    message: str
    remediation: str


_REQUIRED_FIELDS: Mapping[str, str] = {
    "residential_status": "Confirm residential status for FY 2025-26.",
    "total_income_excluding_112a_ltcg": "Provide total income excluding section 112A LTCG.",
    "house_property_count": "Confirm the number of house properties.",
    "section_112a_ltcg": "Provide section 112A long-term capital gains amount.",
    "agricultural_income": "Provide agricultural income amount.",
    "has_business_or_profession_income": "Confirm whether business or professional income exists.",
    "has_short_term_capital_gains": "Confirm whether short-term capital gains exist.",
    "has_lottery_winnings": "Confirm whether lottery winnings exist.",
    "has_racehorse_income": "Confirm whether racehorse activity income exists.",
    "has_special_rate_115bbda_or_115bbe_income": "Confirm whether special-rate income under section 115BBDA or 115BBE exists.",
    "has_retirement_benefit_account_income_or_relief": "Confirm whether retirement benefit account income or relief exists.",
    "has_section_5a_apportionment": "Confirm whether section 5A apportionment applies.",
    "is_company_director": "Confirm whether the taxpayer was a company director.",
    "held_unlisted_equity_shares": "Confirm whether unlisted equity shares were held during the previous year.",
    "has_foreign_assets_or_financial_interest": "Confirm whether foreign assets or financial interest outside India exist.",
    "has_foreign_signing_authority": "Confirm whether signing authority exists in an account outside India.",
    "has_foreign_source_income": "Confirm whether income from any source outside India exists.",
    "has_tds_194n": "Confirm whether TDS under section 194N exists.",
    "has_deferred_esop_tax": "Confirm whether ESOP tax payment or deduction is deferred.",
    "has_brought_forward_or_carry_forward_loss": "Confirm whether any brought-forward or carry-forward loss exists.",
    "has_vda_income_or_transfer": "Confirm whether VDA income or transfer exists.",
}


_BOOLEAN_BLOCKERS: tuple[_BooleanRule, ...] = (
    _BooleanRule(
        "has_business_or_profession_income",
        "BLOCK-003",
        "Profits and gains from business or profession cannot be reported in ITR-1.",
        "Route the taxpayer out of ITR-1 Phase 1 support.",
    ),
    _BooleanRule(
        "has_short_term_capital_gains",
        "BLOCK-004",
        "Short-term capital gains cannot be reported in ITR-1.",
        "Route the taxpayer out of ITR-1 Phase 1 support.",
    ),
    _BooleanRule(
        "has_lottery_winnings",
        "BLOCK-007",
        "Lottery winnings cannot be reported in ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_racehorse_income",
        "BLOCK-008",
        "Income from owning and maintaining racehorses cannot be reported in ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_special_rate_115bbda_or_115bbe_income",
        "BLOCK-009",
        "Income taxable at special rates under section 115BBDA or 115BBE cannot be reported in ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_retirement_benefit_account_income_or_relief",
        "BLOCK-010",
        "Income or relief from a retirement benefit account cannot be reported in ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_section_5a_apportionment",
        "BLOCK-011",
        "Income apportioned under section 5A cannot be reported in ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "is_company_director",
        "BLOCK-013",
        "A company director cannot use ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "held_unlisted_equity_shares",
        "BLOCK-014",
        "A taxpayer who held unlisted equity shares during the previous year cannot use ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_foreign_assets_or_financial_interest",
        "BLOCK-015",
        "Foreign assets or financial interest outside India block ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_foreign_signing_authority",
        "BLOCK-016",
        "Signing authority in an account outside India blocks ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_foreign_source_income",
        "BLOCK-017",
        "Income from any source outside India blocks ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_tds_194n",
        "BLOCK-018",
        "TDS deducted under section 194N blocks ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_deferred_esop_tax",
        "BLOCK-019",
        "Deferred ESOP tax payment or deduction blocks ITR-1.",
        "Use the appropriate non-ITR-1 flow.",
    ),
    _BooleanRule(
        "has_brought_forward_or_carry_forward_loss",
        "BLOCK-020",
        "Brought-forward loss or loss to be carried forward blocks ITR-1.",
        "Use ITR-2 or another appropriate non-ITR-1 flow.",
    ),
)


def evaluate_itr1_eligibility(facts: EligibilityFacts) -> EligibilityEvaluation:
    """Evaluate AY 2026-27 ITR-1 eligibility from normalized facts."""

    validations: list[ValidationResult] = []

    if facts.assessment_year is None:
        validations.append(
            _missing_result(
                field_path="assessment_year",
                message="Assessment Year is required before eligibility can be evaluated.",
                remediation="Provide the Assessment Year for the filing case.",
                facts=facts,
            )
        )
        return EligibilityEvaluation(
            outcome=EligibilityOutcome.NEEDS_MORE_INFORMATION,
            validations=tuple(validations),
        )

    if facts.assessment_year != SUPPORTED_ASSESSMENT_YEAR:
        # Highest-precedence outcome: stop before ITR-1 eligibility checks.
        validations.append(
            ValidationResult(
                validation_id="VAL-AY-UNSUPPORTED-001",
                category=ValidationCategory.UNSUPPORTED,
                severity=Severity.BLOCKING,
                rule_id="AY-UNSUPPORTED-001",
                field_path="assessment_year",
                message=f"Only {SUPPORTED_ASSESSMENT_YEAR} is supported in Phase 1.",
                source_refs=_source_refs(facts, "assessment_year"),
                remediation=(
                    f"Detected Assessment Year: {facts.assessment_year}. "
                    f"Supported Assessment Years: {', '.join(SUPPORTED_ASSESSMENT_YEARS)}. "
                    "Processing stopped before ITR-1 eligibility evaluation."
                ),
            )
        )
        return EligibilityEvaluation(
            outcome=EligibilityOutcome.UNSUPPORTED_ASSESSMENT_YEAR,
            validations=tuple(validations),
        )

    validations.extend(_missing_results(facts))
    validations.extend(_threshold_results(facts))
    validations.extend(_residential_status_results(facts))
    validations.extend(_boolean_blocker_results(facts))
    validations.extend(_route_out_results(facts))
    validations.extend(_warning_results(facts))

    if any(
        result.category is ValidationCategory.UNSUPPORTED
        and result.rule_id != "AY-UNSUPPORTED-001"
        for result in validations
    ):
        outcome = EligibilityOutcome.ROUTE_OUT_OF_PHASE1
    elif any(
        result.category is ValidationCategory.ERROR
        and result.severity is Severity.BLOCKING
        for result in validations
    ):
        outcome = EligibilityOutcome.BLOCK_ITR1
    elif any(
        result.category is ValidationCategory.MISSING_INFORMATION
        for result in validations
    ):
        outcome = EligibilityOutcome.NEEDS_MORE_INFORMATION
    else:
        outcome = EligibilityOutcome.ALLOW_ITR1

    return EligibilityEvaluation(outcome=outcome, validations=tuple(validations))


def _missing_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    results: list[ValidationResult] = []
    for field_path, remediation in _REQUIRED_FIELDS.items():
        if getattr(facts, field_path) is None:
            results.append(
                _missing_result(
                    field_path=field_path,
                    message=f"Required eligibility fact is missing: {field_path}.",
                    remediation=remediation,
                    facts=facts,
                )
            )
    return tuple(results)


def _threshold_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    results: list[ValidationResult] = []

    if (
        facts.total_income_excluding_112a_ltcg is not None
        and facts.total_income_excluding_112a_ltcg > TOTAL_INCOME_LIMIT_EXCLUDING_112A_LTCG
    ):
        results.append(
            _blocking_result(
                facts=facts,
                rule_id="BLOCK-002",
                field_path="total_income_excluding_112a_ltcg",
                message="Total income excluding section 112A LTCG exceeds Rs. 50 lakh.",
                remediation="Use the appropriate non-ITR-1 flow.",
            )
        )

    if facts.house_property_count is not None and facts.house_property_count > HOUSE_PROPERTY_LIMIT:
        results.append(
            _blocking_result(
                facts=facts,
                rule_id="BLOCK-006",
                field_path="house_property_count",
                message="Income from more than two house properties cannot be reported in ITR-1.",
                remediation="Use the appropriate non-ITR-1 flow.",
            )
        )

    if facts.section_112a_ltcg is not None and facts.section_112a_ltcg > SECTION_112A_LTCG_LIMIT:
        results.append(
            _blocking_result(
                facts=facts,
                rule_id="BLOCK-005",
                field_path="section_112a_ltcg",
                message="Section 112A LTCG exceeds Rs. 1.25 lakh.",
                remediation="Use the appropriate non-ITR-1 flow.",
            )
        )

    if facts.agricultural_income is not None and facts.agricultural_income > AGRICULTURAL_INCOME_LIMIT:
        results.append(
            _blocking_result(
                facts=facts,
                rule_id="BLOCK-012",
                field_path="agricultural_income",
                message="Agricultural income exceeds Rs. 5,000.",
                remediation="Use the appropriate non-ITR-1 flow.",
            )
        )

    return tuple(results)


def _residential_status_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    if facts.residential_status is None:
        return ()

    normalized = _normalize_residential_status(facts.residential_status)
    if normalized in {"rnor", "non_resident"}:
        return (
            _blocking_result(
                facts=facts,
                rule_id="BLOCK-001",
                field_path="residential_status",
                message="RNOR and non-resident taxpayers cannot use ITR-1.",
                remediation="Use the appropriate non-ITR-1 flow.",
            ),
        )

    if normalized != "resident":
        return (
            _missing_result(
                field_path="residential_status",
                message="Residential status is not recognized.",
                remediation="Confirm residential status for FY 2025-26.",
                facts=facts,
            ),
        )

    return ()


def _boolean_blocker_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    results: list[ValidationResult] = []
    for rule in _BOOLEAN_BLOCKERS:
        if getattr(facts, rule.field_name) is True:
            results.append(
                _blocking_result(
                    facts=facts,
                    rule_id=rule.rule_id,
                    field_path=rule.field_name,
                    message=rule.message,
                    remediation=rule.remediation,
                )
            )
    return tuple(results)


def _route_out_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    if facts.has_vda_income_or_transfer is not True:
        return ()

    return (
        ValidationResult(
            validation_id="VAL-BLOCK-021",
            category=ValidationCategory.UNSUPPORTED,
            severity=Severity.BLOCKING,
            rule_id="BLOCK-021",
            field_path="has_vda_income_or_transfer",
            message="VDA income or transfer is outside Phase 1 ITR-1 support.",
            source_refs=_source_refs(facts, "has_vda_income_or_transfer"),
            remediation="Route the taxpayer out of Phase 1 ITR-1 support.",
        ),
    )


def _warning_results(facts: EligibilityFacts) -> tuple[ValidationResult, ...]:
    if facts.house_property_count != HOUSE_PROPERTY_LIMIT:
        return ()

    return (
        ValidationResult(
            validation_id="VAL-WARN-004",
            category=ValidationCategory.WARNING,
            severity=Severity.REVIEW_REQUIRED,
            rule_id="WARN-004",
            field_path="house_property_count",
            message="Taxpayer has two house properties; review property details carefully.",
            source_refs=_source_refs(facts, "house_property_count"),
            remediation="Review house-property details before approval.",
        ),
    )


def _blocking_result(
    *,
    facts: EligibilityFacts,
    rule_id: str,
    field_path: str,
    message: str,
    remediation: str,
) -> ValidationResult:
    return ValidationResult(
        validation_id=f"VAL-{rule_id}",
        category=ValidationCategory.ERROR,
        severity=Severity.BLOCKING,
        rule_id=rule_id,
        field_path=field_path,
        message=message,
        source_refs=_source_refs(facts, field_path),
        remediation=remediation,
    )


def _missing_result(
    *,
    field_path: str,
    message: str,
    remediation: str,
    facts: EligibilityFacts,
) -> ValidationResult:
    return ValidationResult(
        validation_id=f"VAL-MISSING-{field_path.upper().replace('_', '-')}",
        category=ValidationCategory.MISSING_INFORMATION,
        severity=Severity.BLOCKING,
        rule_id=f"MISSING-{field_path.upper().replace('_', '-')}",
        field_path=field_path,
        message=message,
        source_refs=_source_refs(facts, field_path),
        remediation=remediation,
    )


def _source_refs(facts: EligibilityFacts, field_path: str) -> tuple[str, ...]:
    refs = facts.source_refs.get(field_path, ())
    return tuple(refs)


def _normalize_residential_status(value: str) -> str:
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    aliases = {
        "resident": "resident",
        "resident_other_than_not_ordinarily_resident": "resident",
        "resident_ordinary": "resident",
        "ror": "resident",
        "resident_but_not_ordinarily_resident": "rnor",
        "resident_not_ordinarily_resident": "rnor",
        "not_ordinarily_resident": "rnor",
        "rnor": "rnor",
        "non_resident": "non_resident",
        "nri": "non_resident",
    }
    return aliases.get(normalized, "unknown")