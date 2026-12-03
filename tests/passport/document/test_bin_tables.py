"""The tables of the bins: bounds, values after the correction, the law, the slices without a level."""

from __future__ import annotations

from typing import Any

from iec.passport.document.bin_tables import axis_table, bound, grid_table, slice_table, table

_ROW: dict[str, Any] = {
    "bin": 2,
    "lower": 0.001953125,
    "upper": 0.00390625,
    "points": 1234,
    "status": "law",
    "raw": 1.5,
    "restored": 0.5,
    "restored_half": 0.2,
    "law": 1.4,
}


def test_a_bound_is_a_whole_number_or_three_significant_digits() -> None:
    assert bound(20.0) == "20"
    assert bound(10240.0) == "10,240"
    assert bound(0.000976) == "0.000976"
    assert bound(0.1) == "0.1"


def test_a_table_has_its_head_and_its_rows() -> None:
    assert table(("A",), [["1"]]) == ["| A |", "|---|", "| 1 |", ""]


def test_an_axis_gives_the_bounds_the_requests_the_value_and_the_law_after_the_correction() -> None:
    lines = axis_table("The density", [_ROW], "Density")
    assert lines[0] == "#### The density"
    assert "| Bin | Density from | Density to | Requests | Value ± half-width | Law |" in lines
    # The law after the correction is the law minus the shift of the bin, 1.5 − 0.5.
    assert "| 2 | 0.00195 | 0.00391 | 1,234 | 0.50 ± 0.20 | 0.40 |" in lines


def test_a_bin_without_a_coefficient_is_excluded_and_the_others_have_their_mark() -> None:
    excluded = {key: _ROW[key] for key in ("bin", "lower", "upper", "points")}
    lines = axis_table("The density", [{**excluded, "status": "excluded"}, {**_ROW, "status": "outlier"}], "Density")
    assert any("| excluded | — |" in line for line in lines)
    assert any("0.50 ± 0.20, outside the law" in line for line in lines)


def test_a_cell_of_the_grid_of_the_rules_has_the_bounds_of_both_axes() -> None:
    cell = {**_ROW, "m_bin": 3, "p_bin": 4, "rules": [3, 4], "density": [0.0078125, 0.015625]}
    lines = grid_table("The cells", [cell], "M")
    assert "| M3·P4 | 3 | 4 | 0.00781 | 0.0156 | 1,234 | 0.50 ± 0.20 | 0.40 |" in lines


def test_a_slice_without_a_level_gives_its_reason() -> None:
    rows = [
        {"words": [41, 80], "cells": 3, "determined": True, "mu_v": 11.0, "half": 1.0, "law": 11.2},
        {"words": [21, 40], "cells": 1, "determined": False, "reason": "fewer than two cells"},
    ]
    lines = slice_table("The levels", rows, "Text, words", "words", 10.0)
    assert "| 1 | 41 | 80 | 3 | 1.00 ± 1.00 | 1.20 |  |" in lines
    assert "| 2 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |" in lines
