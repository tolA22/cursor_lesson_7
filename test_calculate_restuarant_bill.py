"""Tests for calculate_restuarant_bill happy paths and invalid inputs."""

import unittest

from init import calculate_restuarant_bill


class TestCalculateRestuarantBillHappyPaths(unittest.TestCase):
    def test_split_with_tip_without_card(self) -> None:
        """Bill + tip only; card fees are not applied."""
        # $100 + 20% tip = $120 → $30.00 each for 4 people
        self.assertEqual(calculate_restuarant_bill(100, 4, 20), 30.0)

    def test_fee_percentage_ignored_when_not_paying_with_card(self) -> None:
        """fee_percentage is ignored when pay_with_card is False."""
        self.assertEqual(
            calculate_restuarant_bill(100, 4, 20, fee_percentage=2.9, pay_with_card=False),
            30.0,
        )

    def test_split_with_tip_and_card_fees(self) -> None:
        """Bill + tip + card fee when pay_with_card is True."""
        # $100 + 20% tip = $120; 2.9% fee = $3.48 → $123.48 → $30.87 each
        self.assertEqual(
            calculate_restuarant_bill(100, 4, 20, fee_percentage=2.9, pay_with_card=True),
            30.87,
        )

    def test_split_rounds_up_to_cents(self) -> None:
        """Per-person amount is rounded up to two decimal places."""
        # $100 + 15% tip = $115 → $38.333... → $38.34 each for 3 people
        self.assertEqual(calculate_restuarant_bill(100, 3, 15), 38.34)

    def test_split_with_zero_tip(self) -> None:
        """Zero tip is a valid happy path."""
        self.assertEqual(calculate_restuarant_bill(90, 3, 0), 30.0)

    def test_single_person_pays_full_total(self) -> None:
        """One person pays the full tipped (and optionally fee-adjusted) total."""
        # $120 + 0% tip = $120
        self.assertEqual(calculate_restuarant_bill(120, 1, 0), 120.0)
        # $100 + 20% tip = $120; 2.9% fee = $3.48 → $123.48
        self.assertEqual(
            calculate_restuarant_bill(100, 1, 20, fee_percentage=2.9, pay_with_card=True),
            123.48,
        )


class TestCalculateRestuarantBillInvalidInputs(unittest.TestCase):
    def test_zero_people_raises_value_error(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            calculate_restuarant_bill(100, 0, 20)
        self.assertEqual(str(ctx.exception), "Number of people cannot be zero")

    def test_negative_people_raises_value_error(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            calculate_restuarant_bill(100, -1, 20)
        self.assertEqual(str(ctx.exception), "Number of people cannot be negative")

    def test_non_integer_people_raises_type_error(self) -> None:
        with self.assertRaises(TypeError) as ctx:
            calculate_restuarant_bill(100, 2.5, 20)  # type: ignore[arg-type]
        self.assertEqual(str(ctx.exception), "Number of people must be an integer")

    def test_bool_people_raises_type_error(self) -> None:
        with self.assertRaises(TypeError) as ctx:
            calculate_restuarant_bill(100, True, 20)  # type: ignore[arg-type]
        self.assertEqual(str(ctx.exception), "Number of people must be an integer")

    def test_negative_bill_raises_value_error(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            calculate_restuarant_bill(-100, 4, 20)
        self.assertEqual(str(ctx.exception), "Total bill cannot be negative")

    def test_non_numeric_bill_raises_type_error(self) -> None:
        with self.assertRaises(TypeError) as ctx:
            calculate_restuarant_bill("100", 4, 20)  # type: ignore[arg-type]
        self.assertEqual(str(ctx.exception), "Total bill must be a number")

    def test_negative_tip_raises_value_error(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            calculate_restuarant_bill(100, 4, -5)
        self.assertEqual(str(ctx.exception), "Tip percentage cannot be negative")

    def test_non_numeric_tip_raises_type_error(self) -> None:
        with self.assertRaises(TypeError) as ctx:
            calculate_restuarant_bill(100, 4, "20")  # type: ignore[arg-type]
        self.assertEqual(str(ctx.exception), "Tip percentage must be a number")

    def test_negative_fee_with_card_raises_value_error(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            calculate_restuarant_bill(100, 4, 20, fee_percentage=-1, pay_with_card=True)
        self.assertEqual(str(ctx.exception), "Fee percentage cannot be negative")

    def test_non_numeric_fee_with_card_raises_type_error(self) -> None:
        with self.assertRaises(TypeError) as ctx:
            calculate_restuarant_bill(
                100, 4, 20, fee_percentage="2.9", pay_with_card=True  # type: ignore[arg-type]
            )
        self.assertEqual(str(ctx.exception), "Fee percentage must be a number")

    def test_invalid_fee_ignored_when_not_paying_with_card(self) -> None:
        """Invalid fee is not validated when pay_with_card is False."""
        self.assertEqual(
            calculate_restuarant_bill(100, 4, 20, fee_percentage=-1, pay_with_card=False),
            30.0,
        )


if __name__ == "__main__":
    unittest.main()
