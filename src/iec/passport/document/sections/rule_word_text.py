"""The text of the section of H in the passport: the fit, the laws, the level, the capacities, the bins, the figures.

The main capacities of H stand at the start of the document (``capacities_text``).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from iec.passport.document.bin_tables import axis_table, grid_table, slice_table
from iec.passport.document.formula_text import law_lines
from iec.passport.document.sections.capacities_text import capacities_lines
from iec.passport.document.text_cells import figure_links, fit_lines, level_lines, spread_lines

#: The title of the quantity in the document.
TITLE = "H: a rule word on its place is replaced correctly"
_SLICE_LEGEND = (
    r"$\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;",
    r"$\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;",
    r"$\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.",
)
_LEVELS_LEGEND = (
    r"$\mu(u)$ — the level of the slices;",
    r"$u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.",
)
_DENSITY_LEGEND = (
    r"$P(x)$ — the contribution of the density to the logit of a success;",
    r"$x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.",
)
_RULES_LEGEND = (
    r"$M(x)$ — the contribution of the number of rules to the logit of a success;",
    r"$x = \log_2 m$ — the binary logarithm of the number of rules $m$.",
)
_PLACE_LEGEND = (
    r"$R(x)$ — the contribution of the rule number to the logit of a success;",
    r"$x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.",
)
_LEVEL_LEGEND = (
    r"$\alpha$ — the level of the quantity, the logit at the zero point of the loads;",
    r"$\mu_0$ — the law of the levels of the slices at 20 words;",
    r"$\mu_P$ — the law of the density at $p = 2^{-10}$;",
    r"$\lambda_M$ — the law of the number of rules at one rule;",
    r"$\lambda_R$ — the law of the rule number at the first rule of the list.",
)


def rule_word_lines(section: Mapping[str, Any], figures: Sequence[str]) -> list[str]:
    """Return the section of H.

    Args:
        section: The section of the quantity.
        figures: The names of the figures of the quantity by the plan of the figures.
    """
    lines = [f"## {TITLE}", "", *fit_lines(section)]
    if section["status"] != "measured":
        return [*lines, "There are no laws: the fit did not converge.", ""]
    laws, shifts, bins = section["laws"], section["shifts"], section["bins"]
    mu_0 = float(shifts["mu_0"]["value"])
    return [
        *lines,
        *spread_lines(section),
        "### The laws",
        "",
        *law_lines("The law of the length slices", laws["grid"], r"\eta_v(\ell)", r"\ell", _SLICE_LEGEND, "cells"),
        *law_lines("The law of the levels of the slices", laws["grid_plateau"], r"\mu(u)", "u", _LEVELS_LEGEND, "slices"),
        *law_lines("The law of the density", laws["density"], "P(x)", "x", _DENSITY_LEGEND),
        *law_lines("The law of the number of rules", laws["table_size"], "M(x)", "x", _RULES_LEGEND),
        *law_lines("The law of the rule number", laws["rule_position"], "R(x)", "x", _PLACE_LEGEND),
        *level_lines(
            r"\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R",
            _LEVEL_LEGEND,
            (
                (r"$\alpha$", section["alpha"]),
                (r"$\mu_0$", shifts["mu_0"]),
                (r"$\mu_P$", shifts["mu_P"]),
                (r"$\lambda_M$", shifts["lambda_M"]),
                (r"$\lambda_R$", shifts["lambda_R"]),
            ),
        ),
        *capacities_lines("H", section),
        "### The bins after the correction",
        "",
        *grid_table("The cells of the length grid", bins["grid"], "V"),
        *slice_table("The levels of the length slices", bins["slices"], "Text, words", "words", mu_0),
        *axis_table("The density", bins["P"], "Density"),
        *axis_table("The number of rules", bins["M"], "Rules"),
        *axis_table("The rule number", bins["R"], "Rule number"),
        *figure_links("H", figures),
    ]
