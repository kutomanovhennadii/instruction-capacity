"""The bounds of the groups of the variance of the request shift: from the first bin of a group to its last."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from iec.passport.trials.layout.axis_bins import axis_density_p
from iec.passport.trials.layout.bin_layout import BinLayout


def group_bounds(layout: BinLayout, letter: str, bins: Sequence[int]) -> list[float]:
    """Return the bounds of a group of bins of an axis of the load: words, density or rules.

    Args:
        layout: The bin layout of the passport.
        letter: The axis of the group: ``V``, ``P`` or ``M``.
        bins: The numbers of the bins of the group in order.
    """
    first, last = bins[0], bins[-1]
    if letter == "P":
        return [axis_density_p(layout, first)[0], axis_density_p(layout, last)[1]]
    bounds = layout.volume_bounds if letter == "V" else layout.row_bounds
    return [
        float(bounds[min(first, len(bounds)) - 1][0]),
        float(bounds[min(last, len(bounds)) - 1][1]),
    ]


def with_spread_bounds(section: dict[str, Any], layout: BinLayout) -> dict[str, Any]:
    """Return the section of a quantity with the bounds of every group of its spread; no spread - as it is.

    Args:
        section: The section of the quantity.
        layout: The bin layout of the passport.
    """
    spread = section["fit"].get("spread")
    if spread:
        for letter in "VPM":
            for row in spread[letter]:
                row["bounds"] = group_bounds(layout, letter, row["bins"])
    return section
