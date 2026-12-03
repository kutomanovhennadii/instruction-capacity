"""Tests of the numbers of the text of the passport: a small parameter of a law never reads as zero."""

from iec.passport.document.number_text import number, parameter, with_error


def test_parameter_keeps_fixed_digits_for_ordinary_numbers() -> None:
    assert parameter(13.968368) == number(13.968368) == "13.97"
    assert parameter(-1.280721, 3) == "−1.281"
    assert parameter(0.0) == "0.00"


def test_parameter_keeps_two_significant_digits_of_a_small_number() -> None:
    assert parameter(0.0006516823860805488) == "0.00065"
    assert parameter(0.0019852869044342998) == "0.0020"
    assert parameter(-0.004) == "−0.0040"
    assert parameter(0.0004, 3) == "0.00040"


def test_parameter_writes_a_tiny_number_by_a_power_of_ten() -> None:
    assert parameter(1.234e-6) == "1.2·10⁻⁶"
    assert parameter(-5e-9) == "−5.0·10⁻⁹"


def test_a_capacity_and_its_error_have_one_precision() -> None:
    assert with_error(36.64, 3.81) == "36.6 ± 3.8"
    assert with_error(17376.2, 3817.9) == "17,376 ± 3,818"
    assert with_error(206994.6, 503606.0) == "206,995 ± 503,606"
    # From a million on the number and its error have a common power of ten.
    assert with_error(5.4273e7, 7.854e7) == "(5.4 ± 7.9)·10⁷"
    assert with_error(2.966e11, 1.488e12) == "(3.0 ± 14.9)·10¹¹"
