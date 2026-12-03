"""The formulas of the laws as LaTeX, the symbols of their parameters and the text of a law.

A law of the passport is a formula on a line of its own, a legend with a line for every symbol and a table of its parameters
with their meanings and values. The symbols of the formula and of the table are the same. The formulas are the LaTeX of the forms
of the collection (``laws.forms``) over the abscissa of a block, ``{x}``: the document finds the formula by the name of the
form that the published law names.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from iec.infrastructure.exceptions import ContractViolationError
from iec.passport.document.number_text import number, parameter

#: Error code: the document has no formula for the form of a published law.
FORMULA_UNKNOWN = "FORMULA_UNKNOWN"
_CORNER = r"\left[({x} - x_*) + \sqrt{({x} - x_*)^2 + \omega^2}\,\right]"
_SMOOTH_MINIMUM = (
    r"\frac{1}{2}\left[(\kappa\,{x} + \lambda) + \mu"
    r" - \sqrt{(\kappa\,{x} + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]"
)
#: The LaTeX of the forms over the abscissa ``{x}``.
FORMULAS: Mapping[str, str] = {
    "linear": r"a + b\,{x}",
    "logarithmic": r"a + b\,\log_2({x}/x_0)",
    "log_linear": r"a + b\,\log_2({x}/x_0) + c\,{x}",
    "log_linear_load": r"a + b\,{x} + c\,p",
    "hyperbolic": r"c + \frac{A}{{x}}",
    "fractional_hyperbolic": r"c + \frac{A}{1 + {x}/x_0}",
    "slanted_hyperbolic": r"\mu + \frac{\kappa}{2}" + _CORNER,
    "two_slope_hyperbolic": r"\mu + \beta\,({x} - x_*) + \frac{\kappa}{2}" + _CORNER,
    "asymptotic_hyperbolic": _SMOOTH_MINIMUM,
    "shared_line_hyperbolic": _SMOOTH_MINIMUM,
    "exponential": r"c + A\,e^{-{x}/\tau}",
    "binary_exponential": r"\mu - A\cdot 2^{\gamma {x}}",
    "saturation": r"\mu - A\left(1 - e^{-{x}/x_c}\right)",
    "power": r"\lambda - A\left({x}^{\gamma} - 1\right)",
}
#: The names of the forms of the laws in the text.
FORM_NAMES: Mapping[str, str] = {
    "linear": "a line",
    "slanted_hyperbolic": "a slanted hyperbola",
    "asymptotic_hyperbolic": "a two-asymptote hyperbola",
    "shared_line_hyperbolic": "a two-asymptote hyperbola with a falling line shared by the slices",
    "two_slope_hyperbolic": "a two-slope hyperbola",
    "binary_exponential": "a binary exponential",
    "saturation": "a saturation",
    "hyperbolic": "a hyperbola",
    "exponential": "an exponential",
    "logarithmic": "a logarithmic law",
    "log_linear_load": "a logarithm plus a line",
}
#: The symbols of the parameters in the text.
SYMBOLS: Mapping[str, str] = {
    "a": "$a$",
    "b": "$b$",
    "c": "$c$",
    "A": "$A$",
    "mu": r"$\mu$",
    "kappa": r"$\kappa$",
    "lambda": r"$\lambda$",
    "omega": r"$\omega$",
    "corner": "$x_*$",
    "gamma": r"$\gamma$",
    "beta": r"$\beta$",
    "tau": r"$\tau$",
    "x0": "$x_0$",
    "x_c": "$x_c$",
}
#: What the parameters are by the form and the name; the empty form - any form.
MEANINGS: Mapping[tuple[str, str], str] = {
    ("", "a"): "the value of the law at the zero of the abscissa",
    ("", "b"): "the slope",
    ("", "c"): "the coefficient of the load",
    ("", "A"): "the amplitude of the change",
    ("", "mu"): "the level",
    ("", "kappa"): "the slope of the falling asymptote",
    ("", "lambda"): "the intercept of the falling asymptote at the zero of the abscissa",
    ("", "omega"): "the width of the corner",
    ("", "corner"): "the abscissa of the corner",
    ("", "gamma"): "the exponent of the change per unit of the abscissa",
    ("", "beta"): "the slope of the left asymptote",
    ("", "tau"): "the length of the decay",
    ("", "x0"): "the scale of the load",
    ("", "x_c"): "the length of the saturation",
    ("two_slope_hyperbolic", "mu"): "the level at the crossing of the asymptotes",
    ("two_slope_hyperbolic", "kappa"): "the change of the slope at the corner",
    ("exponential", "c"): "the level far from the zero of the abscissa",
    ("exponential", "A"): "the change from the zero of the abscissa",
    ("log_linear_load", "b"): "the coefficient of the logarithm of the load",
}


def meaning(form: str, name: str) -> str:
    """Return what a parameter of a form is."""
    return MEANINGS.get((form, name), MEANINGS.get(("", name), ""))


def formula_line(law: Mapping[str, Any], left: str, symbol: str) -> str:
    """Return the formula of a law as a display formula ``left = …``.

    Args:
        law: The published law: its ``law_form`` and ``params``.
        left: The left side of the formula.
        symbol: The symbol of the abscissa in the formula.

    Raises:
        ContractViolationError: ``FORMULA_UNKNOWN`` - the document has no formula for the form.
    """
    template = FORMULAS.get(law["law_form"])
    if template is None:
        raise ContractViolationError(
            f"the document has no formula for the form '{law['law_form']}'",
            error_code=FORMULA_UNKNOWN,
        )
    body = template.replace("{x}", symbol)
    return f"$${left} = {body}$$"


def parameter_lines(law: Mapping[str, Any]) -> list[str]:
    """Return the table of the parameters of a law: symbol, meaning, value with its half-width."""
    lines = ["| Parameter | Meaning | Value ± half-width |", "|---|---|---|"]
    for name, value in law["params"].items():
        lines.append(
            f"| {SYMBOLS.get(name, name)} | {meaning(law['law_form'], name)} | "
            f"{parameter(float(value))} ± {parameter(float(law['half'][name]))} |"
        )
    return [*lines, ""]


def law_lines(
    title: str,
    law: Mapping[str, Any],
    left: str,
    symbol: str,
    legend: Sequence[str],
    units: str = "bins",
) -> list[str]:
    """Return the text of a law: the form the data chose, its formula, the legend, the table of its parameters.

    Args:
        title: The block as the text names it, such as ``The law of the density``.
        law: The published law of the block (``laws.block_choice.law_entry``, ``laws.grid_slices.slice_entry``).
        left: The left side of the formula.
        symbol: The symbol of the abscissa in the formula.
        legend: A line for every symbol of the formula that the table does not explain.
        units: What the law goes through: ``bins``, ``cells`` or ``slices``.
    """
    chosen = f"chosen by the smallest QAIC among {len(law['candidates'])} forms"
    if law.get("fallback"):
        chosen = "the line, because no candidate converged"
    form = FORM_NAMES.get(law["law_form"], law["law_form"])
    held = ", ".join(SYMBOLS.get(name, name) for name in law["held"])
    lines = [
        f"**{title}.** {form[0].upper()}{form[1:]}, {chosen}; "
        rf"$\chi^2 = {number(float(law['chi2']), 1)}$ over {law['n_points']} {units}.",
        "",
        formula_line(law, left, symbol),
        "",
        *(f"- {line}" for line in legend),
        "",
        *parameter_lines(law),
    ]
    if held:
        lines += [f"On the bound of its range: {held}.", ""]
    return lines
