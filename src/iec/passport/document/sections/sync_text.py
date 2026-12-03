"""The text of the section of P_sync in the passport: the fit, the laws, the level, the capacities, the bins, the figures.

The main capacities of P_sync stand at the start of the document (``capacities_text``).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from iec.passport.document.bin_tables import grid_table, slice_table
from iec.passport.document.formula_text import law_lines
from iec.passport.document.sections.capacities_text import capacities_lines
from iec.passport.document.text_cells import figure_links, fit_lines, level_lines, spread_lines

#: The title of the quantity in the document.
TITLE = "P_sync: a word of the text stands on its place"
_LEVEL_LEGEND = (
    r"$\alpha$ — the level of the quantity, the logit at the zero point of the loads;",
    r"$\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;",
    r"$\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.",
)
_SLICE_LEGEND = (
    r"$\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;",
    r"$\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;",
    r"$\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.",
)
_PLATEAU_LEGEND = (
    r"$\mu(u)$ — the plateau of the length slices;",
    r"$u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.",
)
_RULES_SLICE_LEGEND = (
    r"$\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;",
    r"$x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;",
    r"$\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.",
)
_RULES_PLATEAU_LEGEND = (
    r"$M(x)$ — the plateau of the slices of the number of rules;",
    r"$x = \log_2 m$ — the binary logarithm of the number of rules $m$.",
)


def sync_lines(section: Mapping[str, Any], figures: Sequence[str]) -> list[str]:
    """Return the section of P_sync.

    Args:
        section: The section of the quantity.
        figures: The names of the figures of the quantity by the plan of the figures.
    """
    lines = [f"## {TITLE}", "", *fit_lines(section)]
    if section["status"] != "measured":
        return [*lines, "There are no laws: the fit or a law did not converge.", ""]
    laws, shifts, bins = section["laws"], section["shifts"], section["bins"]
    return [
        *lines,
        *spread_lines(section),
        "### The laws of the length grid",
        "",
        *law_lines("The law of the length slices", laws["grid"], r"\eta_v(\ell)", r"\ell", _SLICE_LEGEND, "cells"),
        *law_lines("The law of the plateau", laws["grid_plateau"], r"\mu(u)", "u", _PLATEAU_LEGEND, "slices"),
        "### The laws of the grid of the number of rules and the density",
        "",
        *law_lines("The law of the slices of the number of rules", laws["rules_grid"], r"\eta_m(x)", "x", _RULES_SLICE_LEGEND, "cells"),
        *law_lines("The law of the number of rules", laws["rules_plateau"], "M(x)", "x", _RULES_PLATEAU_LEGEND, "slices"),
        *level_lines(
            r"\alpha = \delta_{VS} + \delta_M",
            _LEVEL_LEGEND,
            (
                (r"$\alpha$", section["alpha"]),
                (r"$\delta_{VS}$", shifts["delta_VS"]),
                (r"$\delta_M$", shifts["delta_M"]),
            ),
        ),
        *capacities_lines("P_sync", section),
        "### The bins after the correction",
        "",
        *grid_table("The cells of the length grid", bins["grid"], "V"),
        *slice_table("The plateaus of the length slices", bins["slices"], "Text, words", "words", 0.0),
        *grid_table("The cells of the grid of the number of rules and the density", bins["rules_grid"], "M"),
        *slice_table("The plateaus of the slices of the number of rules", bins["rules_slices"], "Rules", "rules", 0.0),
        *figure_links("P_sync", figures),
    ]
