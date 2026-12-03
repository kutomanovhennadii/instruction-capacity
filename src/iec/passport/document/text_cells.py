"""The cells of the text of the passport: the fit, the capacities, the spread, the links to the figures.

The document computes nothing: every number comes from the passport dictionary. A capacity is written
by the law with its interval, a value beyond the measured area marked as a continuation of the law,
and next to it by the bins; what a status says is a table, not a chain of branches. A number that the
passport holds as ``null`` because a floating-point number does not hold it is written as more than
10³⁰⁸, and a capacity whose root lies past the end of its search as more than 10¹².
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import Any

from iec.passport.document.bin_tables import bound, table
from iec.passport.document.law_drawings import SPREAD_SYMBOLS
from iec.passport.document.number_text import number, parameter, size
from iec.passport.measurement_files import FIGURES_DIRNAME

#: The names of the capacities in the table.
CAPACITY_NAMES = {
    "fatigue_capacity_words": "fatigue capacity, words",
    "instruction_capacity": "instruction capacity, rules",
}
#: The methods of a fit in the sentence about it.
FIT_METHODS = {
    "glmm_heterogeneous": (
        "GLMM with heterogeneous random-intercept variance, that is with the shift of a request "
        "whose variance depends on the load"
    ),
    "glmm": "GLMM with homogeneous random-intercept variance: one variance of the shift for all requests",
    "logit": (
        "the logit without the shift of a request: the shift did not converge, and the numbers are "
        "not comparable with other measurements"
    ),
    "none": "the fit did not converge",
}
#: The formulas of the approximations of the spread as LaTeX over the symbol of the axis, ``{x}``.
SPREAD_FORMULAS: Mapping[str, str] = {
    "line": r"a + b\,\log_2 {x}",
    "hyperbola": r"c + \frac{A}{1 + {x}/{x}_0}",
    "inverse": r"c + \frac{A}{{x}}",
}
#: The names of the bins of an axis by the prefix of their columns.
BIN_NAMES: Mapping[str, str] = {
    "v_bin": "text length",
    "ql_bin": "share of the answer",
    "p_bin": "density",
    "m_bin": "number of rules",
    "r_bin": "rule number",
}
#: The letters of the two axes of a cell of a grid by the prefix of its column.
CELL_LETTERS: Mapping[str, tuple[str, str]] = {"vs": ("V", "S"), "mp": ("M", "P")}
#: The axes of the spread and their names in the table.
SPREAD_AXES = (("V", "text length, words"), ("P", "density"), ("M", "number of rules"))
#: The mark of a capacity by a law by its status; a status without a mark is written plain.
LAW_MARKS = {
    "extrapolated": ", continuation of the law",
}
#: A number of a capacity by the law past the largest floating-point number, about ``1.8·10³⁰⁸``.
PAST_FLOAT = "more than 10³⁰⁸"
#: A capacity whose law falls but reaches the level only past the end of its search, ``2⁴⁰``.
PAST_SEARCH = "more than 10¹²"
#: The text of a capacity by the bins that has no value, by its status.
BINS_TEXTS: Mapping[str, Callable[[Mapping[str, Any]], str]] = {
    "beyond_support": lambda row: (
        f"at least {row['lower_bound']}, reserve left {number(float(row['reserve_left']))}"
    ),
    "below_one_rule": lambda row: "below one rule",
}


def with_half(row: Mapping[str, Any]) -> str:
    """Write a quantity with the half-width of its interval.

    Args:
        row: ``value`` and ``half``.
    """
    return f"{number(float(row['value']))} ± {number(float(row['half']))}"


def law_number(value: float | None) -> str:
    """Write a capacity by the law or a bound of its interval; ``None`` is past the largest float.

    Args:
        value: The number of the row, ``None`` when a floating-point number does not hold it.
    """
    return PAST_FLOAT if value is None else size(float(value))


def law_cell(row: Mapping[str, Any]) -> str:
    """Write a capacity by the law: the value, the interval, the mark of its status.

    A law without a root gives a row without a value and without an interval.

    Args:
        row: The row of the capacity by the law.
    """
    if row.get("status") == "beyond_range":
        return PAST_SEARCH
    if row.get("value") is None and "interval" not in row:
        return "none: the law gives no root"
    low, high = row["interval"]
    mark = LAW_MARKS.get(row["status"], "")
    return f"{law_number(row['value'])} ({law_number(low)}–{law_number(high)}){mark}"


def bins_cell(row: Mapping[str, Any] | None) -> str:
    """Write a capacity by the bins: its value or the text of its status.

    Args:
        row: The row of the capacity by the bins, or ``None`` without one.
    """
    if row is None:
        return "-"
    text = BINS_TEXTS.get(row["status"])
    if text is not None:
        return text(row)
    return size(float(row["value"]))


def capacity_rows(rows: Sequence[Mapping[str, Any]]) -> list[str]:
    """Return the table of the capacities of a quantity: capacity, level, law, bins.

    Args:
        rows: The capacities of the section.
    """
    lines = [
        "| Capacity | q | By the law | By the bins |",
        "|---|---|---|---|",
    ]
    for row in rows:
        if row["method"] != "law":
            continue
        twin = next(
            (
                other
                for other in rows
                if other["method"] == "bins"
                and other["key"] == row["key"]
                and other["level"] == row["level"]
            ),
            None,
        )
        level = "-" if row.get("level") is None else f"{float(row['level']):g}"
        lines.append(
            f"| {CAPACITY_NAMES[row['key']]} | {level} | {law_cell(row)} | {bins_cell(twin)} |"
        )
    return lines


def bin_name(column: str) -> str:
    """Name a bin or a cell as the tables of the bins name it, by the column of the fit.

    Args:
        column: The name of the column, such as ``vs_3_1`` or ``p_bin_4``.
    """
    prefix, _, rest = column.partition("_")
    if prefix in CELL_LETTERS:
        (first, second), (low, high) = CELL_LETTERS[prefix], rest.split("_")
        return f"{first}{low}·{second}{high}"
    prefix, _, number_of = column.rpartition("_")
    return f"{BIN_NAMES.get(prefix, prefix)} {number_of}"


def level_lines(
    formula: str,
    legend: Sequence[str],
    terms: Sequence[tuple[str, Mapping[str, Any]]],
) -> list[str]:
    """Return the part of the level: its formula, the legend and the table of the level and of its terms.

    Args:
        formula: The formula of the level as LaTeX.
        legend: A line for every symbol of the formula.
        terms: The symbol of the level and of every term with ``value`` and ``half``, the level first.
    """
    return [
        "### The level",
        "",
        f"$${formula}$$",
        "",
        *(f"- {line}" for line in legend),
        "",
        *table(("Term", "Value ± half-width"), [(symbol, with_half(row)) for symbol, row in terms]),
    ]


def fit_lines(section: Mapping[str, Any]) -> list[str]:
    """Return the table of the facts of the fit of a quantity.

    Args:
        section: The section of the quantity.
    """
    fit = section["fit"]
    half = fit.get("sigma2_half")
    if fit["sigma2"] is None:
        sigma = "none"
    elif half is None:
        sigma = number(float(fit["sigma2"]))
    else:
        sigma = f"{number(float(fit['sigma2']))} ± {number(float(half))}"
    kind = "mean over the requests" if fit["method"] == "glmm_heterogeneous" else "common to all requests"
    rows = [
        ("Model", section["model"]),
        ("Weights of the requests", f"by the cube {section['weights'].replace(' x ', ' × ')}"),
        ("Method", FIT_METHODS[fit["method"]]),
        (f"Variance of the request shift, {kind}", sigma),
        ("Requests", f"{fit['points']:,}"),
        ("Trials", f"{fit['trials']:,}"),
        ("Failures", f"{fit['failures']:,}"),
        ("Parameters", str(fit["parameters"])),
        ("Removed bins", ", ".join(bin_name(name) for name in fit["dropped"]) or "none"),
    ]
    lines = ["### The fit", "", *table(("Fact", "Value"), rows)]
    against = fit.get("spread_against_data")
    if against:
        lines += [
            "The variance by the load turned bins against the median request of the data, so the quantity keeps one "
            f"variance: {'; '.join(against)}.",
            "",
        ]
    return lines


def figure_links(folder: str, names: Sequence[str]) -> list[str]:
    """Return the figures of a quantity, one paragraph each.

    Args:
        folder: The folder of the quantity under ``figures/``.
        names: The names of the figures without the extension.
    """
    lines: list[str] = []
    for name in names:
        lines += [f"![{folder}: {name.replace('-', ' ')}]({FIGURES_DIRNAME}/{folder}/{name}.png)", ""]
    return lines


def spread_lines(section: Mapping[str, Any]) -> list[str]:
    """Return the table of the variance of the shift by the groups of the axes; no spread - nothing.

    Args:
        section: The section of the quantity.
    """
    spread = section["fit"].get("spread")
    if spread is None:
        return []
    lines = [
        "### The variance of the request shift",
        "",
        "The variance of the shift depends on the load:",
        "",
        r"$$\ln\sigma_j = z_j\cdot\gamma$$",
        "",
        r"- $\sigma_j$ — the standard deviation of the shift of the request $j$;",
        r"- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;",
        r"- $\gamma$ — the parameters of the groups.",
        "",
        f"It has {spread['parameters']} parameters more than one variance, and "
        rf"$2\,\Delta\ln L$ = {number(float(spread['loglik_gain']), 1)}. "
        r"The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged "
        "over the requests.",
        "",
        r"| Axis | Group | From | To | Share of the requests | $\sigma^2$ |",
        "|---|---|---|---|---|---|",
    ]
    for letter, name in SPREAD_AXES:
        for position, row in enumerate(spread[letter], start=1):
            low, high = row["bounds"]
            lines.append(
                f"| {name} | {position} | {bound(float(low))} | {bound(float(high))} | "
                f"{number(float(row['share']))} | "
                f"{number(float(row['sigma2']))} ± {number(float(row['half']))} |"
            )
    laws = section.get("spread_laws")
    if laws:
        lines += [
            "",
            r"The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.",
            "",
            r"| Axis | Approximation | Parameters | $\chi^2$ |",
            "|---|---|---|---|",
        ]
        for letter, name in SPREAD_AXES:
            law = laws.get(letter)
            if law is None:
                continue
            symbol = SPREAD_SYMBOLS[letter]
            formula = SPREAD_FORMULAS[law["form"]].replace("{x}", symbol)
            params = ", ".join(
                f"${f'{symbol}_0' if key == 'x0' else key}$ = {parameter(float(value))}"
                for key, value in law["params"].items()
            )
            lines.append(
                f"| {name} | ${formula}$ | {params} | "
                f"{number(float(law['chi2']), 1)} over {law['n_points']} groups |"
            )
    return [*lines, ""]
