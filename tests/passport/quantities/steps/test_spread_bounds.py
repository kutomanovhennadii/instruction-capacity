"""The bounds of the groups of the variance of the request shift."""

from __future__ import annotations

from iec.passport.quantities.steps.spread_bounds import group_bounds, with_spread_bounds
from iec.passport.trials.layout.bin_layout import BinLayout, doubling_bounds

LAYOUT = BinLayout(
    volume_bounds=doubling_bounds(20, 640),
    density_bounds=doubling_bounds(1, 16),
    row_bounds=doubling_bounds(1, 8),
    density_reference=3,
)


def test_a_group_of_lengths_takes_the_bounds_of_its_first_and_last_bins() -> None:
    assert group_bounds(LAYOUT, "V", (2, 3)) == [21.0, 80.0]


def test_a_group_of_rules_takes_the_bounds_of_its_bins() -> None:
    assert group_bounds(LAYOUT, "M", (3,)) == [3.0, 4.0]


def test_a_group_of_densities_grows_towards_one() -> None:
    low, high = group_bounds(LAYOUT, "P", (1,))
    assert 0.0 < low < high <= 1.0


def test_only_a_section_with_a_spread_gets_bounds() -> None:
    plain = {"fit": {"method": "glmm"}}
    assert with_spread_bounds(plain, LAYOUT) == {"fit": {"method": "glmm"}}
    rows = {letter: [{"bins": [1]}] for letter in "VPM"}
    section = with_spread_bounds({"fit": {"spread": dict(rows)}}, LAYOUT)
    assert section["fit"]["spread"]["V"][0]["bounds"] == [1.0, 20.0]
