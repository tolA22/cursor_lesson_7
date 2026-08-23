"""
Bill splitting CLI tool with validation and calculation flow.

Flow between init.py and utils.py:
- The main function in init.py prompts the user for the number of people, total bill,
  tip percentage, whether paying by card, and (if so) the credit card fee percentage.
- These inputs are passed to calculate_restuarant_bill (also in init.py), which is responsible for
  orchestrating validation and computation.
- Before any calculation, calculate_restuarant_bill uses the following validation functions from utils.py:
    - validate_number_of_people: Ensures the number of people is a positive integer.
    - validate_total_bill: Ensures the total bill is a non-negative number.
    - validate_tip_percentage: Ensures the tip percentage is a non-negative number.
    - validate_fee_percentage: Ensures the fee percentage is a non-negative number
      (via calculate_credit_card_fees, only when pay_with_card is True).
- If all validations pass, calculate_restuarant_bill computes the total including tip, optionally adds
  credit card fees when pay_with_card is True, divides by the number of people, and
  rounds the amount up to two decimal places.
- The result (how much each person should pay) is printed to the user.
- All validation logic lives in utils.py, keeping input checks separate from the
  calculation and user interaction logic in init.py.
"""

import math

from utils import (
    validate_fee_percentage,
    validate_number_of_people,
    validate_percent_off,
    validate_tip_percentage,
    validate_total_bill,
)


def calculate_credit_card_fees(
    total_amount: float, fee_percentage: float
) -> float:
    """Calculate credit card fees for an order payment.

    Args:
        total_amount: The order amount before fees.
        fee_percentage: Fee as a percentage of the order total.

    Returns:
        The credit card fee amount, rounded up to two decimal places.

    Raises:
        ValueError: If total_amount or fee_percentage is negative.
        TypeError: If arguments have invalid types.
    """
    validate_total_bill(total_amount)
    validate_fee_percentage(fee_percentage)

    fee = total_amount * (fee_percentage / 100)
    return math.ceil(fee * 100) / 100


def add_discount(total_amount: float, percent_off: float) -> float:
    """Apply a percentage discount to a total amount.

    Args:
        total_amount: The amount before discount.
        percent_off: Discount as a percentage of the total amount.

    Returns:
        The discounted amount, rounded to two decimal places.

    Raises:
        ValueError: If total_amount is negative, or if percent_off is
            negative or greater than 100.
        TypeError: If arguments have invalid types.
    """
    validate_total_bill(total_amount)
    validate_percent_off(percent_off)

    discounted = total_amount * (1 - percent_off / 100)
    return math.ceil(discounted * 100) / 100


def calculate_restuarant_bill(
    total_bill: float,
    number_of_people: int,
    tip_percentage: float,
    fee_percentage: float = 0.0,
    pay_with_card: bool = False,
) -> float:
    """Split a bill evenly among people, including tip and optional card fees.

    Args:
        total_bill: The bill amount before tip.
        number_of_people: How many people are splitting the bill.
        tip_percentage: Tip as a percentage of the total bill.
        fee_percentage: Credit card fee as a percentage of the tipped total.
        pay_with_card: If True, apply credit card fees; if False, ignore them.

    Returns:
        The amount each person should pay, rounded up to two decimal places.

    Raises:
        ValueError: If number_of_people is zero or negative, or if
            total_bill, tip_percentage, or fee_percentage is negative.
        TypeError: If arguments have invalid types.
    """

    


    validate_total_bill(total_bill)
    validate_number_of_people(number_of_people)
    validate_tip_percentage(tip_percentage)

    total_with_tip = total_bill * (1 + tip_percentage / 100)
    if pay_with_card:
        fee = calculate_credit_card_fees(total_with_tip, fee_percentage)
        grand_total = format_amount_per_person(total_with_tip + fee)
    else:
        grand_total = format_amount_per_person(total_with_tip)

    per_person = grand_total / number_of_people
    return format_amount_per_person(per_person)

def format_amount_per_person(amount: float) -> float:
    """Format the amount per person using math.ceil to 2 decimal places."""
    return math.ceil(amount * 100) / 100

def main() -> None:
    """Prompt for bill details and print each person's share."""
    number_of_people = int(input("Number of persons: "))
    total_bill = float(input("Total bill: "))
    tip_percentage = float(input("Tip percentage: "))
    pay_with_card = input("Pay with card? (y/n): ").strip().lower() in (
        "y",
        "yes",
        "true",
        "1",
    )
    fee_percentage = 0.0
    if pay_with_card:
        fee_percentage = float(input("Credit card fee percentage: "))

    amount = calculate_restuarant_bill(
        total_bill,
        number_of_people,
        tip_percentage,
        fee_percentage,
        pay_with_card,
    )
    print(f"Each person should pay: ${amount:.2f}")


if __name__ == "__main__":
    main()
