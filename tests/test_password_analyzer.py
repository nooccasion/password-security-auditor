import unittest

from password_analyzer import (
    check_length,
    has_uppercase,
    has_lowercase,
    has_number,
    has_special_character,
    get_strength,
    generate_report
)


class TestPasswordAnalyzer(unittest.TestCase):

    def test_check_length_valid(self):
        self.assertTrue(check_length("Password123!"))
    def test_check_length_invalid(self):
        self.assertFalse(check_length("Pass123!"))
)
