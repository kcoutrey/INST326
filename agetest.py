import unittest
from age import calculate_age

class TestCalculateAge(unittest.TestCase):
    def test_zero(self):
        """Test when birth year is equal to zero, or when current_year - 
        birth_year is equal to zero."""
        assert calculate_age(2025) == 0

    def test_negative(self):
        """Testing to get a negative value."""
        if calculate_age() < 0:
            assert False

    def test_ancient(self):
        """Testing an extremelt large age."""
        assert calculate_age(1900) == 125