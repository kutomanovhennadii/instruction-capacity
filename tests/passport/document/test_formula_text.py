"""The formulas of the laws as LaTeX, the symbols of their parameters and the text of a law."""

from __future__ import annotations

from typing import Any

import pytest

from iec.infrastructure.exceptions import ContractViolationError
from iec.passport.document.formula_text import FORMULA_UNKNOWN, FORMULAS, formula_line, law_lines
from iec.passport.laws.forms.form_registry import LAW_FORMS


def _law(form: str, **extra: Any) -> dict[str, Any]:
    return {
        "law_form": form,
        "params": {"a": 1.0, "b": -0.5},
        "half": {"a": 0.1, "b": 0.2},
        "held": [],
        "chi2": 3.0,
        "n_points": 8,
        "candidates": [{"form": "linear"}, {"form": "slanted_hyperbolic"}],
        **extra,
    }


def test_every_form_of_the_collection_has_a_formula() -> None:
    assert set(LAW_FORMS) <= set(FORMULAS)


def test_the_formula_stands_over_the_symbol_of_the_abscissa() -> None:
    assert formula_line(_law("linear"), "M(x)", "x") == r"$$M(x) = a + b\,x$$"
    assert r"\sqrt{(u - x_*)^2 + \omega^2}" in formula_line(_law("slanted_hyperbolic"), r"\mu(u)", "u")


def test_a_form_without_a_formula_is_an_error() -> None:
    with pytest.raises(ContractViolationError) as caught:
        formula_line(_law("cubic"), "M(x)", "x")
    assert caught.value.error_code == FORMULA_UNKNOWN


def test_a_law_gives_its_form_its_formula_its_legend_and_its_parameters() -> None:
    lines = law_lines("The law of the number of rules", _law("linear"), "M(x)", "x", ("$x$ — the abscissa.",), "slices")
    assert lines[0] == (
        "**The law of the number of rules.** A line, chosen by the smallest QAIC among 2 forms; "
        r"$\chi^2 = 3.0$ over 8 slices."
    )
    assert "- $x$ — the abscissa." in lines
    assert "| $b$ | the slope | −0.50 ± 0.20 |" in lines
    assert not any(line.startswith("On the bound") for line in lines)


def test_a_held_parameter_and_a_fallback_are_named() -> None:
    lines = law_lines("The law", _law("linear", held=["b"], fallback=True), "M(x)", "x", ())
    assert "because no candidate converged" in lines[0]
    assert "On the bound of its range: $b$." in lines
