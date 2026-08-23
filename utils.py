"""Validation helpers for the bill splitting app."""


def validate_number_of_people(number_of_people: int) -> None:
    """Validate that the number of people is a positive integer.

    Args:
        number_of_people: How many people are splitting the bill.

    Raises:
        ValueError: If number_of_people is zero or negative.
        TypeError: If number_of_people is not an int.
    """
    if not isinstance(number_of_people, int) or isinstance(number_of_people, bool):
        raise TypeError("Number of people must be an integer")
    if number_of_people == 0:
        raise ValueError("Number of people cannot be zero")
    if number_of_people < 0:
        raise ValueError("Number of people cannot be negative")


def validate_total_bill(total_bill: float) -> None:
    """Validate that the total bill amount is non-negative.

    Args:
        total_bill: The bill amount before tip.

    Raises:
        TypeError: If total_bill is not a number.
        ValueError: If total_bill is negative.
    """
    if isinstance(total_bill, bool) or not isinstance(total_bill, (int, float)):
        raise TypeError("Total bill must be a number")
    if total_bill < 0:
        raise ValueError("Total bill cannot be negative")


def validate_tip_percentage(tip_percentage: float) -> None:
    """Validate that the tip percentage is non-negative.

    Args:
        tip_percentage: Tip as a percentage of the total bill.

    Raises:
        TypeError: If tip_percentage is not a number.
        ValueError: If tip_percentage is negative.
    """
    if isinstance(tip_percentage, bool) or not isinstance(
        tip_percentage, (int, float)
    ):
        raise TypeError("Tip percentage must be a number")
    if tip_percentage < 0:
        raise ValueError("Tip percentage cannot be negative")


def validate_percent_off(percent_off: float) -> None:
    """Validate that the discount percentage is between 0 and 100.

    Args:
        percent_off: Discount as a percentage of the total amount.

    Raises:
        TypeError: If percent_off is not a number.
        ValueError: If percent_off is negative or greater than 100.
    """
    if isinstance(percent_off, bool) or not isinstance(percent_off, (int, float)):
        raise TypeError("Percent off must be a number")
    if percent_off < 0:
        raise ValueError("Percent off cannot be negative")
    if percent_off > 100:
        raise ValueError("Percent off cannot be greater than 100")


def validate_fee_percentage(fee_percentage: float) -> None:
    """Validate that the credit card fee percentage is non-negative.

    Args:
        fee_percentage: Fee as a percentage of the order total.

    Raises:
        TypeError: If fee_percentage is not a number.
        ValueError: If fee_percentage is negative.
    """
    if isinstance(fee_percentage, bool) or not isinstance(
        fee_percentage, (int, float)
    ):
        raise TypeError("Fee percentage must be a number")
    if fee_percentage < 0:
        raise ValueError("Fee percentage cannot be negative")
