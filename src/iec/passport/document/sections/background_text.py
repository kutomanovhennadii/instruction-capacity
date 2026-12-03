"""The text of the section of F in the passport: the fit, the laws, the level, the capacities, the bins, the figures.

The main capacities of F stand at the start of the document (``capacities_text``).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from iec.passport.document.bin_tables import axis_table
from iec.passport.document.formula_text import law_lines
from iec.passport.document.number_text import number
from iec.passport.document.sections.capacities_text import capacities_lines
from iec.passport.document.text_cells import figure_links, fit_lines, level_lines, spread_lines

#: The title of the quantity in the document.
TITLE = "F: a misfire on a background word on its place"
_LENGTH_LEGEND = (
    r"$V(u)$ — the contribution of the text length to the logit of no misfire;",
    r"$u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.",
)
_SHARE_LEGEND = (
    r"$Q(q)$ — the contribution of the share of the answer to the logit of no misfire;",
    r"$q = s/v$ — the share of the answer already written.",
)
_DENSITY_LEGEND = (
    r"$P(x)$ — the contribution of the density to the logit of no misfire;",
    r"$x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.",
)
_RULES_LEGEND = (
    r"$M(x)$ — the contribution of the number of rules to the logit of no misfire;",
    r"$x = \log_2 m$ — the binary logarithm of the number of rules $m$.",
)
_LEVEL_LEGEND = (
    r"$\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;",
    r"$V(20)$ — the law of the length at 20 words;",
    r"$Q(0)$ — the law of the share of the answer at its start;",
    r"$\delta_P$ — the maximum of the law of the density;",
    r"$M(1)$ — the law of the number of rules at one rule.",
)


def background_lines(section: Mapping[str, Any], figures: Sequence[str]) -> list[str]:
    """Return the section of F.

    Args:
        section: The section of the quantity.
        figures: The names of the figures of the quantity by the plan of the figures.
    """
    lines = [f"## {TITLE}", "", *fit_lines(section)]
    if section["status"] != "measured":
        return [*lines, "There are no laws: the fit did not converge.", ""]
    laws, shifts, bins = section["laws"], section["shifts"], section["bins"]
    return [
        *lines,
        *spread_lines(section),
        "### The laws",
        "",
        "The laws run through the bins without the poorly determined ones; a bin weighs "
        "$1/(\\sigma_i^2 + \\tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full "
        "covariance of the bins.",
        "",
        *law_lines("The law of the length", laws["V"], "V(u)", "u", _LENGTH_LEGEND),
        *law_lines("The law of the share of the answer", laws["q"], "Q(q)", "q", _SHARE_LEGEND),
        f"A fall of {number(laws['q']['at_0'] - laws['q']['at_1'])} over the whole answer.",
        "",
        *law_lines("The law of the density", laws["P"], "P(x)", "x", _DENSITY_LEGEND),
        *law_lines("The law of the number of rules", laws["M"], "M(x)", "x", _RULES_LEGEND),
        *level_lines(
            r"\alpha_F = V(20) + Q(0) + \delta_P + M(1)",
            _LEVEL_LEGEND,
            (
                (r"$\alpha_F$", section["alpha"]),
                ("$V(20)$", shifts["V(20)"]),
                ("$Q(0)$", shifts["q(0)"]),
                (r"$\delta_P$", shifts["delta_P"]),
                ("$M(1)$", shifts["M(1)"]),
            ),
        ),
        "The maximum of the law of the density stands at the density "
        f"{number(float(laws['P']['p_top']), 4)}. "
        f"The edge of the measured area: {section['edge_rules']} rules and {section['edge_words']:,} words.",
        "",
        *capacities_lines("F", section),
        "### The bins after the correction",
        "",
        *axis_table("The text length", bins["V"], "Text, words"),
        *axis_table("The share of the answer", bins["q"], "Share"),
        *axis_table("The density", bins["P"], "Density"),
        *axis_table("The number of rules", bins["M"], "Rules"),
        *figure_links("F", figures),
    ]
