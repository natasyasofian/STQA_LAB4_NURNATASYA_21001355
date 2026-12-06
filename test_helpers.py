"""
test_helpers.py - Lab 4 Automated Unit Testing
Tests for the supplied helpers.py. Do not modify helpers.py.
Run: python -m pytest -v
"""

from datetime import date
import pytest

from helpers import (
    add_days,
    days_between,
    format_currency,
    is_business_day,
    is_valid_email,
    is_valid_priority,
    slugify,
    truncate_title,
)


class TestFormatCurrency:
    def test_zero_amount(self):
        assert format_currency(0) == "$0.00"

    def test_positive_amount(self):
        assert format_currency(19.9) == "$19.90"

    def test_negative_amount(self):
        assert format_currency(-50) == "-$50.00"

    def test_large_amount_uses_thousands_separator(self):
        assert format_currency(1234567) == "$1,234,567.00"

    def test_decimal_rounding(self):
        assert format_currency(12.345) == "$12.35"

    def test_rejects_text(self):
        with pytest.raises(TypeError):
            format_currency("free")

    def test_rejects_none(self):
        with pytest.raises(TypeError):
            format_currency(None)


class TestTruncateTitle:
    def test_title_shorter_than_limit(self):
        assert truncate_title("Task", 10) == "Task"

    def test_title_exactly_at_limit(self):
        assert truncate_title("1234567890", 10) == "1234567890"

    def test_title_one_character_over_limit(self):
        assert truncate_title("12345678901", 10) == "1234567..."

    def test_empty_title(self):
        assert truncate_title("", 10) == ""

    def test_small_limit(self):
        assert truncate_title("Testing", 3) == "Tes"

    def test_rejects_non_string(self):
        with pytest.raises(TypeError):
            truncate_title(123, 10)


class TestSlugify:
    def test_converts_spaces_to_hyphens(self):
        assert slugify("Hello World") == "hello-world"

    def test_converts_special_characters(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_repeated_spaces_become_one_hyphen(self):
        assert slugify("one   two") == "one-two"

    def test_strips_leading_and_trailing_spaces(self):
        assert slugify("  Python Testing  ") == "python-testing"

    def test_empty_string(self):
        assert slugify("") == ""

    def test_rejects_non_string(self):
        with pytest.raises(TypeError):
            slugify(100)


class TestDaysBetween:
    def test_same_date(self):
        d = date(2026, 1, 1)
        assert days_between(d, d) == 0

    def test_later_date(self):
        assert days_between(date(2026, 1, 1), date(2026, 1, 11)) == 10

    def test_reversed_order_returns_negative(self):
        assert days_between(date(2026, 1, 11), date(2026, 1, 1)) == -10

    def test_across_year_boundary(self):
        assert days_between(date(2025, 12, 31), date(2026, 1, 2)) == 2


class TestIsBusinessDay:
    @pytest.mark.parametrize(
        "day, expected",
        [
            (date(2026, 12, 7), True),   # Monday
            (date(2026, 12, 11), True),  # Friday
            (date(2026, 12, 12), False), # Saturday
            (date(2026, 12, 13), False), # Sunday
        ],
    )
    def test_weekday_and_weekend(self, day, expected):
        assert is_business_day(day) is expected


class TestAddDays:
    def test_add_positive_days(self):
        assert add_days(date(2026, 1, 1), 10) == date(2026, 1, 11)

    def test_add_negative_days(self):
        assert add_days(date(2026, 1, 10), -5) == date(2026, 1, 5)

    def test_cross_month_end(self):
        assert add_days(date(2026, 1, 31), 1) == date(2026, 2, 1)

    def test_leap_day(self):
        assert add_days(date(2028, 2, 28), 1) == date(2028, 2, 29)


class TestIsValidEmail:
    @pytest.mark.parametrize(
        "email, expected",
        [
            ("student@example.com", True),
            ("name.surname@utp.edu.my", True),
            ("student.example.com", False),
            ("student@", False),
            ("", False),
            (None, False),
            ("two@@example.com", False),
            ("student name@example.com", False),
        ],
    )
    def test_email_validation(self, email, expected):
        assert is_valid_email(email) is expected


class TestIsValidPriority:
    @pytest.mark.parametrize(
        "priority, expected",
        [
            (1, True),
            (2, True),
            (3, True),
            (4, True),
            (5, True),
            (0, False),
            (-1, False),
            (6, False),
            (2.5, False),
            ("3", False),
            (True, False),
        ],
    )
    def test_priority_validation(self, priority, expected):
        assert is_valid_priority(priority) is expected
