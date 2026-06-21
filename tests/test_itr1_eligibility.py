from __future__ import annotations

import unittest

from backend.tax_agent import (
    EligibilityFacts,
    EligibilityOutcome,
    ValidationCategory,
    evaluate_itr1_eligibility,
)


def eligible_facts(**overrides: object) -> EligibilityFacts:
    values: dict[str, object] = {
        "assessment_year": "AY 2026-27",
        "residential_status": "resident",
        "total_income_excluding_112a_ltcg": 1_200_000,
        "house_property_count": 0,
        "section_112a_ltcg": 0,
        "agricultural_income": 0,
        "has_business_or_profession_income": False,
        "has_short_term_capital_gains": False,
        "has_lottery_winnings": False,
        "has_racehorse_income": False,
        "has_special_rate_115bbda_or_115bbe_income": False,
        "has_retirement_benefit_account_income_or_relief": False,
        "has_section_5a_apportionment": False,
        "is_company_director": False,
        "held_unlisted_equity_shares": False,
        "has_foreign_assets_or_financial_interest": False,
        "has_foreign_signing_authority": False,
        "has_foreign_source_income": False,
        "has_tds_194n": False,
        "has_deferred_esop_tax": False,
        "has_brought_forward_or_carry_forward_loss": False,
        "has_vda_income_or_transfer": False,
        "source_refs": {},
    }
    values.update(overrides)
    return EligibilityFacts(**values)  # type: ignore[arg-type]


class Itr1EligibilityTests(unittest.TestCase):
    def assert_outcome(self, facts: EligibilityFacts, outcome: EligibilityOutcome) -> None:
        self.assertEqual(evaluate_itr1_eligibility(facts).outcome, outcome)

    def test_simple_eligible_salaried_taxpayer(self) -> None:
        """FX-ITR1-001."""

        result = evaluate_itr1_eligibility(eligible_facts())

        self.assertEqual(result.outcome, EligibilityOutcome.ALLOW_ITR1)
        self.assertEqual(result.blocking_rule_ids, ())

    def test_two_house_properties_allowed_with_review_warning(self) -> None:
        """FX-ITR1-002."""

        result = evaluate_itr1_eligibility(eligible_facts(house_property_count=2))

        self.assertEqual(result.outcome, EligibilityOutcome.ALLOW_ITR1)
        self.assertEqual(result.warning_ids, ("WARN-004",))

    def test_more_than_two_house_properties_blocks_itr1(self) -> None:
        """FX-ITR1-003."""

        result = evaluate_itr1_eligibility(eligible_facts(house_property_count=3))

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-006", result.blocking_rule_ids)

    def test_section_112a_ltcg_within_limit_allows_itr1(self) -> None:
        """FX-ITR1-004."""

        self.assert_outcome(
            eligible_facts(section_112a_ltcg=120_000),
            EligibilityOutcome.ALLOW_ITR1,
        )

    def test_section_112a_ltcg_above_limit_blocks_itr1(self) -> None:
        """FX-ITR1-005."""

        result = evaluate_itr1_eligibility(eligible_facts(section_112a_ltcg=130_000))

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-005", result.blocking_rule_ids)

    def test_short_term_capital_gains_block_itr1(self) -> None:
        """FX-ITR1-006."""

        result = evaluate_itr1_eligibility(eligible_facts(has_short_term_capital_gains=True))

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-004", result.blocking_rule_ids)

    def test_foreign_asset_and_signing_authority_block_itr1(self) -> None:
        """FX-ITR1-007."""

        result = evaluate_itr1_eligibility(
            eligible_facts(
                has_foreign_assets_or_financial_interest=True,
                has_foreign_signing_authority=True,
            )
        )

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-015", result.blocking_rule_ids)
        self.assertIn("BLOCK-016", result.blocking_rule_ids)

    def test_tds_194n_blocks_itr1(self) -> None:
        """FX-ITR1-008."""

        result = evaluate_itr1_eligibility(eligible_facts(has_tds_194n=True))

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-018", result.blocking_rule_ids)

    def test_vda_transfer_routes_out_of_phase1(self) -> None:
        """FX-ITR1-009."""

        result = evaluate_itr1_eligibility(eligible_facts(has_vda_income_or_transfer=True))

        self.assertEqual(result.outcome, EligibilityOutcome.ROUTE_OUT_OF_PHASE1)
        self.assertIn("BLOCK-021", result.blocking_rule_ids)
        self.assertEqual(result.validations[0].category, ValidationCategory.UNSUPPORTED)

    def test_rnor_and_non_resident_block_itr1(self) -> None:
        """FX-ITR1-010."""

        for residential_status in ("rnor", "non_resident"):
            with self.subTest(residential_status=residential_status):
                result = evaluate_itr1_eligibility(
                    eligible_facts(residential_status=residential_status)
                )

                self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
                self.assertIn("BLOCK-001", result.blocking_rule_ids)

    def test_missing_residential_status_needs_more_information(self) -> None:
        """FX-ITR1-011."""

        result = evaluate_itr1_eligibility(eligible_facts(residential_status=None))

        self.assertEqual(result.outcome, EligibilityOutcome.NEEDS_MORE_INFORMATION)
        self.assertIn("residential_status", result.missing_field_paths)
        self.assertEqual(result.blocking_rule_ids, ())

    def test_unsupported_assessment_year_stops_before_eligibility(self) -> None:
        """FX-ITR1-012."""

        result = evaluate_itr1_eligibility(
            eligible_facts(
                assessment_year="AY 2025-26",
                residential_status="rnor",
                has_short_term_capital_gains=True,
            )
        )

        self.assertEqual(result.outcome, EligibilityOutcome.UNSUPPORTED_ASSESSMENT_YEAR)
        self.assertEqual(result.blocking_rule_ids, ("AY-UNSUPPORTED-001",))

    def test_total_income_at_limit_allows_itr1(self) -> None:
        """FX-ITR1-013."""

        self.assert_outcome(
            eligible_facts(total_income_excluding_112a_ltcg=5_000_000),
            EligibilityOutcome.ALLOW_ITR1,
        )

    def test_total_income_above_limit_blocks_itr1(self) -> None:
        """FX-ITR1-014."""

        result = evaluate_itr1_eligibility(
            eligible_facts(total_income_excluding_112a_ltcg=5_000_001)
        )

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-002", result.blocking_rule_ids)

    def test_section_112a_ltcg_at_limit_allows_itr1(self) -> None:
        """FX-ITR1-015."""

        self.assert_outcome(
            eligible_facts(section_112a_ltcg=125_000),
            EligibilityOutcome.ALLOW_ITR1,
        )

    def test_agricultural_income_at_limit_allows_itr1(self) -> None:
        """FX-ITR1-016."""

        self.assert_outcome(
            eligible_facts(agricultural_income=5_000),
            EligibilityOutcome.ALLOW_ITR1,
        )

    def test_agricultural_income_above_limit_blocks_itr1(self) -> None:
        """FX-ITR1-017."""

        result = evaluate_itr1_eligibility(eligible_facts(agricultural_income=5_001))

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-012", result.blocking_rule_ids)

    def test_vda_with_hard_blocker_routes_out_of_phase1(self) -> None:
        """FX-ITR1-018."""

        result = evaluate_itr1_eligibility(
            eligible_facts(
                has_vda_income_or_transfer=True,
                has_short_term_capital_gains=True,
            )
        )

        self.assertEqual(result.outcome, EligibilityOutcome.ROUTE_OUT_OF_PHASE1)
        self.assertIn("BLOCK-021", result.blocking_rule_ids)
        self.assertIn("BLOCK-004", result.blocking_rule_ids)

    def test_hard_blocker_with_missing_fact_blocks_itr1(self) -> None:
        """FX-ITR1-019."""

        result = evaluate_itr1_eligibility(
            eligible_facts(
                residential_status=None,
                has_short_term_capital_gains=True,
            )
        )

        self.assertEqual(result.outcome, EligibilityOutcome.BLOCK_ITR1)
        self.assertIn("BLOCK-004", result.blocking_rule_ids)
        self.assertIn("residential_status", result.missing_field_paths)

    def test_source_refs_are_preserved_on_validation_results(self) -> None:
        result = evaluate_itr1_eligibility(
            eligible_facts(
                total_income_excluding_112a_ltcg=5_000_001,
                source_refs={
                    "total_income_excluding_112a_ltcg": (
                        "fixture:FX-ITR1-014.total_income_excluding_112a_ltcg",
                    )
                },
            )
        )

        total_income_result = next(
            validation
            for validation in result.validations
            if validation.rule_id == "BLOCK-002"
        )
        self.assertEqual(
            total_income_result.source_refs,
            ("fixture:FX-ITR1-014.total_income_excluding_112a_ltcg",),
        )


if __name__ == "__main__":
    unittest.main()