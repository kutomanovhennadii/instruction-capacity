"""The text of the standard stress test in the passport: the numbers at its point, the structure of its errors, its definition.

The definition and the reading of the numbers follow the accepted text of the test, ``docs/08-stress-test.md``.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from iec.passport.document.bin_tables import table
from iec.passport.document.number_text import number

#: The kinds of errors in the order of the text and their names.
KINDS = (
    ("synchronization", "Synchronization"),
    ("replacements", "Replacements"),
    ("background", "Background"),
)
#: The text of a test without a point, by its status.
STATUS_TEXTS = {
    "below_one_rule": "the combined error of the last word reaches one half already at one rule",
    "beyond_range": "the combined error of the last word does not reach one half up to 2²⁰ rules",
    "no_laws": "a quantity has no laws",
}


def _value(row: Mapping[str, Any], digits: int = 1) -> str:
    """Write a number of the test with its half-width; a number the passport holds as ``null`` is not defined."""
    if row.get("value") is None:
        return "not defined"
    if row.get("half") is None:
        return number(float(row["value"]), digits)
    return f"{number(float(row['value']), digits)} ± {number(float(row['half']), digits)}"


def _definition(protocol: Mapping[str, Any]) -> list[str]:
    """Return the definition of the test and the reading of its numbers, by the accepted text of the test."""
    density = float(protocol["density"])
    words = int(protocol["words_per_rule"])
    return [
        "### How the test is defined",
        "",
        "The standard stress test describes how a model behaves as the complexity of a task with fixed "
        "proportions of the load increases step by step. The complexity increases until the probability of an "
        "error on the last word of the text reaches 50%. The density of replacements in the test is "
        f"{number(density, 1)}, and the text has one rule per {words} words: with $m$ rules the text has "
        f"$T = {words}\\,m$ words and $D = {1 / density:g}\\,m$ distinct words, each of them repeated "
        f"{words * density:g} times. The length of the text and the number of rules increase together, keeping "
        "these proportions.",
        "",
        "The point of 50% is set by the combined error of the last word of the median request:",
        "",
        r"$$E = 1 - P_{\mathrm{sync}}\cdot H = 0.5$$",
        "",
        r"- $P_{\mathrm{sync}}$ — the probability that the word keeps its place in the text;",
        r"- $H$ — the conditional probability that the replacement is made correctly on a kept place.",
        "",
        "False replacements of background words do not enter the definition of the point, but they are measured at the point found.",
        "",
        "The influence of each load is set by its price in the logit of the probability of the correct outcome "
        "of the last word. The influence keeps its sign: a negative value means that the load lowers the "
        "probability of an error of that kind. The three shares of the influence sum to 100; when the total "
        "price of the loads is zero or less, the influence is not defined. In the synchronization the number of rules and the density "
        "act together: the price of the rules is the fall of the law of the number of rules, and the price of the density the rest of the fall. "
        "The mean share of errors over the text is computed over all its words for the median request. Every number has a 95% confidence "
        "interval by the delta method; the parameters of the three quantities are taken independent, since "
        "the passport has no covariances between its sections.",
        "",
    ]


def stress_test_lines(section: Mapping[str, Any]) -> list[str]:
    """Return the section of the standard stress test: the point of 50% and the kinds of errors as two tables."""
    lines = ["## The standard stress test", ""]
    definition = _definition(section["protocol"])
    if section["status"] not in ("measured", "extrapolated"):
        return [*lines, f"There is no point: {STATUS_TEXTS[section['status']]}.", "", *definition]
    mark = " (a continuation of the laws)" if section["status"] == "extrapolated" else ""
    structure = section["structure"]
    point = [
        ("Text length, words", f"{_value(section['words'], 0)}{mark}"),
        ("Number of rules", f"{_value(section['rules'])}{mark}"),
        ("Combined error of the last word, %", number(float(section["combined_error_at_point"]), 0)),
        ("Combined error over the text for the median request, %", _value(section["combined_text_errors"])),
    ]
    shares = [
        "Share of 100 errors at the point",
        *(_value(structure[key]) for key, _ in KINDS),
    ]
    rows = [
        shares,
        ["Errors over the text, %", *(_value(section[key]["text_errors"]) for key, _ in KINDS)],
    ]
    for load, name in (("length", "Influence of length"), ("density", "Influence of density"), ("rules", "Influence of the number of rules")):
        rows.append([name, *(_value(section[key]["influence"][load]) for key, _ in KINDS)])
    return [
        *lines,
        "The point of 50%: the task at which the combined error of the last word reaches one half for the median request.",
        "",
        *table(("Quantity", "Value"), point),
        "The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the "
        "100 errors; the influence is per 100 errors of the kind at the last word.",
        "",
        *table(("", *(name for _, name in KINDS)), rows),
        *definition,
    ]
