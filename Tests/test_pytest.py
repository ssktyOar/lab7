import pytest
from test_module import safe_divide
from test_module import safe_string_append

@pytest.mark.parametrize("a,b,expected", [(6, 2, 3.0), (5, 0, float('inf')), (-10, -2, 5.0)])

def test_safe_divide(a, b, expected):
    assert safe_divide(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [('6', 2, '62'), (5, 0.1, '50.1'), (pytest, 'O hi', None)])

def test_safe_string_append(a, b, expected):
    assert safe_string_append(a, b) == expected