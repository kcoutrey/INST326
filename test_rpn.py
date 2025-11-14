import pytest
from rpn import evaluate as e

# Edge Case Tests

def test_single_integer():
    assert e("2") == pytest.approx(2.0)
    
def test_single_float():
    assert e("3.6") == pytest.approx(3.6)
     
def test_negative_number():
    assert e("-9") == pytest.approx(-9.0)
    
def test_two_digit():
    assert e("31") == pytest.approx(31.0)
    
# Happy Case Tests

def test_addition():
    assert e("3 4 +") == pytest.approx(7.0)
    
def test_subtraction():
    assert e("10 9 -") == pytest.approx(1.0)

def test_multiplication():
    assert e("9 3 *") == pytest.approx(27.0)
    
def test_division():
    assert e("15 5 /") == pytest.approx(3.0)
    
def test_three_numbers_two_different_operands():
    assert e("9 5 1 - +") == pytest.approx(13.0)
    
def test_two_numbers_operand_number():
    assert e("3 2 * 6 +") == pytest.approx(12.0)