import pytest

from roman import convert


def test_single_symbol_i():
    assert convert("I") == 1


def test_single_symbol_v():
    assert convert("V") == 5


def test_single_symbol_x():
    assert convert("X") == 10


def test_single_symbol_l():
    assert convert("L") == 50


def test_single_symbol_c():
    assert convert("C") == 100


def test_single_symbol_d():
    assert convert("D") == 500


def test_single_symbol_m():
    assert convert("M") == 1000


def test_multiple_same_symbols():
    assert convert("II") == 2
    assert convert("III") == 3


def test_different_symbols_are_added():
    assert convert("VI") == 6
    assert convert("XVI") == 16


def test_basic_subtractive_notation():
    assert convert("IV") == 4
    assert convert("IX") == 9


def test_tens_subtractive_notation():
    assert convert("XL") == 40
    assert convert("XC") == 90


def test_hundreds_subtractive_notation():
    assert convert("CD") == 400
    assert convert("CM") == 900


def test_digit_and_subtractive_combination():
    assert convert("XIX") == 19


def test_more_complex_numbers():
    assert convert("XIV") == 14
    assert convert("XXIV") == 24
    assert convert("XLII") == 42
    assert convert("XCIX") == 99
    assert convert("CDXLIV") == 444
    assert convert("MCMXCIV") == 1994


def test_invalid_vx():
    with pytest.raises(ValueError):
        convert("VX")


def test_invalid_xxc():
    with pytest.raises(ValueError):
        convert("XXC")


def test_invalid_il():
    with pytest.raises(ValueError):
        convert("IL")


def test_invalid_ic():
    with pytest.raises(ValueError):
        convert("IC")


def test_invalid_xm():
    with pytest.raises(ValueError):
        convert("XM")


def test_too_many_repeated_i():
    with pytest.raises(ValueError):
        convert("IIII")


def test_v_cannot_repeat():
    with pytest.raises(ValueError):
        convert("VV")


def test_l_cannot_repeat():
    with pytest.raises(ValueError):
        convert("LL")


def test_d_cannot_repeat():
    with pytest.raises(ValueError):
        convert("DD")


def test_repeated_subtractive_pair():
    with pytest.raises(ValueError):
        convert("IXIX")


def test_empty_string():
    with pytest.raises(ValueError):
        convert("")


def test_invalid_character():
    with pytest.raises(ValueError):
        convert("ABC")


def test_lowercase_input():
    with pytest.raises(ValueError):
        convert("xiv")


def test_non_string_input():
    with pytest.raises(ValueError):
        convert(10)