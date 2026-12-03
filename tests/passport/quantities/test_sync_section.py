"""The section of P_sync: its matrix, the laws and capacities on known laws."""

from __future__ import annotations

import math
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from iec.passport.fitting.chain.fit_paths import METHOD_GLMM, METHOD_NONE
from iec.passport.fitting.glmm_fit import marginal_threshold
from iec.passport.fitting.variable_fit import VariableFit
from iec.passport.laws.forms.hyperbolic_forms import AsymptoticHyperbolicForm, SlantedHyperbolicForm
from iec.passport.laws.forms.law_assignment import build_law_assignment, load_law_assignment_config
from iec.passport.laws.grid_slices import SLICE_LEVEL, slice_value
from iec.passport.laws.plateau_grid import vs_curve
from iec.passport.quantities.sync_section import (
    LOG_RULES_TOP,
    P_ZERO,
    _log_word_root,
    sync_design,
    sync_laws,
)
from iec.passport.trials.design.folded_design import (
    AxisBin,
    AxisTable,
    CrossCell,
    GridCell,
    VariableDesign,
)
from iec.passport.trials.layout.bin_layout import BinLayout, doubling_bounds, locate_bin
from iec.passport.trials.place_trials import PointTrials

#: The forms of the laws of the passport.
ASSIGNMENT = build_law_assignment(
    load_law_assignment_config(Path(__file__).resolve().parents[3] / "config" / "passport_laws.yaml")
)
HYPERBOLA = SlantedHyperbolicForm()
SHARED = AsymptoticHyperbolicForm()

LAYOUT = BinLayout(
    volume_bounds=doubling_bounds(20, 10240),
    density_bounds=doubling_bounds(1, 512),
    row_bounds=doubling_bounds(1, 16),
    density_reference=locate_bin(4, doubling_bounds(1, 512)),
)
#: κ_S, λ_S, ω_S of the length slices and μ₀, κ_V, u*, ω_V of the plateau of the known length grid.
SLICES = np.array([-3.0, 40.0, 1.5])
PLATEAU = np.array([20.0, -3.0, 5.3, 0.001])
#: κ, λ, ω of the common line of the slices of the number of rules, and the plateau of one rule and the slope over log₂ m.
RULES_LINE = np.array([-2.0, 14.0, 1.0])
RULES_LEVEL, RULES_SLOPE = 10.0, -1.0
SIGMA2 = 4.0
#: The number of the reference bin of the density and the reference cell of the crossed grid.
P_REFERENCE = 8
M_BINS, P_BINS = range(1, 6), range(1, 11)


def _density_of(number: int) -> float:
    return 2.0 ** (number - 11 + 0.5) if number < 10 else 1.0


def _rules_of(number: int) -> float:
    return 2.0 ** (number - 1)


def _rules_surface(m: float, p: float, slope: float = RULES_SLOPE) -> float:
    """The known grid of the number of rules × density: the plateau of a slice and the common falling line."""
    level = RULES_LEVEL + slope * math.log2(m)
    x = math.log2(p / P_ZERO)
    params = np.array([RULES_LINE[0], RULES_LINE[1], RULES_LINE[2], level])
    return float(SHARED.value(params, np.array([x]))[0])


def _point(key: str, D: int, n: int, m: int) -> PointTrials:  # noqa: N803
    return PointTrials(key=key, D=D, n=n, m=m, sync=((1, 10, 1, 21.8),), rule=(), background=(), totals={})


def _known_fit(slope: float = RULES_SLOPE) -> tuple[VariableDesign, VariableFit]:
    """Coefficients exactly on the known laws, with small independent errors."""
    cells: list[GridCell] = []
    abscissae: dict[str, dict[str, float]] = {}
    theta: list[float] = []
    names: list[str] = []
    for v_bin in range(3, 11):
        lower, upper = LAYOUT.volume_bounds[v_bin - 1]
        u = v_bin - 2.0
        for s_bin in range(1, v_bin + 2):
            name = f"vs_{v_bin}_{s_bin}"
            x = 5.0 * 2.0 ** (s_bin - 1)
            cells.append(GridCell(v_bin, s_bin, name, lower, upper, 100, 10, 20, 20))
            abscissae[name] = {"x": x, "u": u}
            names.append(name)
            theta.append(
                float(
                    vs_curve(AsymptoticHyperbolicForm(), SLICES, HYPERBOLA, PLATEAU, np.array([[math.log2(x), u]]))[0]
                )
            )
    p_bins = tuple(
        AxisBin(number, _density_of(number) / 1.5, _density_of(number) * 1.5, f"p_bin_{number}", 100, 10, 20, 20)
        for number in P_BINS
    )
    m_bins = tuple(
        AxisBin(number, _rules_of(number), _rules_of(number), f"m_bin_{number}", 100, 10, 20, 20) for number in M_BINS
    )
    for item in p_bins:
        abscissae[item.name] = {"p": _density_of(item.number)}
    for item in m_bins:
        abscissae[item.name] = {"m": _rules_of(item.number)}
    reference = (1, P_REFERENCE)
    base = _rules_surface(_rules_of(1), _density_of(P_REFERENCE), slope)
    cross: list[CrossCell] = []
    for m in M_BINS:
        for p in P_BINS:
            name = f"mp_{m}_{p}"
            cross.append(CrossCell(m, p, name, 100, 10, 20, 20))
            abscissae[name] = {"m": _rules_of(m), "p": _density_of(p)}
            if (m, p) != reference:
                names.append(name)
                theta.append(_rules_surface(_rules_of(m), _density_of(p), slope) - base)
    size = len(names)
    design = VariableDesign(
        variable="P_sync",
        x=np.zeros((1, size)),
        failures=np.zeros(1),
        trials=np.ones(1),
        run=np.zeros(1, dtype=np.int64),
        point_keys=("a",),
        names=tuple(names),
        cells=tuple(cells),
        axes={"P": AxisTable("P", p_bins, P_REFERENCE), "M": AxisTable("M", m_bins, 1)},
        abscissae=abscissae,
        cross=tuple(cross),
        cross_reference=reference,
    )
    covariance = np.eye(size) * 1e-4
    fit = VariableFit(
        variable="P_sync",
        method=METHOD_GLMM,
        names=tuple(names),
        theta=tuple(theta),
        se=tuple(float(value) for value in np.sqrt(np.diag(covariance))),
        covariance=tuple(tuple(float(value) for value in row) for row in covariance),
        dropped=(),
        sigma2=SIGMA2,
        sigma2_covariance=(*([0.0] * size), 0.01),
        steps=1,
        rows=1,
        points=1,
        failures=10,
        trials=100,
    )
    return design, fit


def _level(slope: float = RULES_SLOPE) -> float:
    """The level of the known fit: the plateau of the length grid at the zero of its axis and the plateau of one rule."""
    base = _rules_surface(_rules_of(1), _density_of(P_REFERENCE), slope)
    return 20.0 + RULES_LEVEL - base


def test_matrix_crosses_the_rules_and_the_density() -> None:
    points = [_point("a", 40, 1, 2), _point("b", 40, 4, 1)]
    design = sync_design(points, LAYOUT, {"a": 1.0, "b": 1.0})
    assert not [name for name in design.names if name.startswith(("m_bin_", "p_bin_"))]
    assert [name for name in design.names if name.startswith("mp_")] or len(design.cross) == 2
    assert set(design.axes) == {"P", "M"}
    assert [name for name in design.names if name.startswith("vs_")]


def test_the_laws_take_the_forms_of_their_data() -> None:
    design, fit = _known_fit()
    laws = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)["laws"]
    assert set(laws) == {"grid", "grid_plateau", "rules_grid", "rules_plateau"}
    assert laws["grid"]["law_form"] == "asymptotic_hyperbolic"
    assert laws["grid_plateau"]["law_form"] == "slanted_hyperbolic"
    assert laws["rules_grid"]["law_form"] == "shared_line_hyperbolic"
    # The cells are counted from the reference cell, so the line of the coding of the fit is the true one minus its coefficient.
    base = _rules_surface(_rules_of(1), _density_of(P_REFERENCE))
    assert [laws["rules_grid"]["params"][name] for name in ("kappa", "lambda", "omega")] == pytest.approx(
        [RULES_LINE[0], RULES_LINE[1] - base, RULES_LINE[2]], abs=0.02
    )
    assert laws["rules_grid"]["chi2"] == pytest.approx(0.0, abs=1e-4)
    assert laws["rules_plateau"]["law_form"] == "linear"
    assert laws["rules_plateau"]["params"]["b"] == pytest.approx(RULES_SLOPE, abs=0.01)
    # The slices take the hyperbola of the two candidates; the simple one is no candidate.
    assert {entry["form"] for entry in laws["rules_grid"]["candidates"]} == {
        "shared_line_hyperbolic",
        "binary_exponential",
    }


def test_laws_level_and_capacities_on_known_laws() -> None:
    design, fit = _known_fit()
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    assert section["status"] == "measured"
    assert section["model"] == "VS-MP"
    assert section["fit"]["method"] == METHOD_GLMM
    assert "spread" not in section["fit"] and "spread_laws" not in section
    assert section["shifts"]["delta_VS"]["value"] == pytest.approx(20.0, abs=0.05)
    assert section["alpha"]["value"] == pytest.approx(_level(), abs=0.05)
    assert section["alpha"]["half"] > 0.0
    by_key = {(row["key"], row["level"]): row for row in section["capacities"] if row["method"] == "law"}
    assert set(by_key) == {("instruction_capacity", 0.5), ("fatigue_capacity_words", 0.5)}
    # The fatigue capacity: the full law of the length grid at one rule, v = s, reaches the threshold zero.
    grid, plateau = section["laws"]["grid"], section["laws"]["grid_plateau"]
    slices = np.array([grid["params"][name] for name in ("kappa", "lambda", "omega")])
    plateau_params = np.array([plateau["params"][name] for name in HYPERBOLA.parameters])
    delta_m = section["shifts"]["delta_M"]["value"]
    log_s = math.log2(by_key[("fatigue_capacity_words", 0.5)]["value"])
    point = np.array([[log_s, max(log_s - math.log2(20.0), 0.0)]])
    value = vs_curve(AsymptoticHyperbolicForm(), slices, HYPERBOLA, plateau_params, point)[0]
    assert value + delta_m == pytest.approx(0.0, abs=1e-6)


def test_the_law_covariance_follows_the_published_laws() -> None:
    design, fit = _known_fit()
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    laws = section["laws"]
    published = {
        "slices": laws["grid"],
        "plateau": laws["grid_plateau"],
        "rules_slices": laws["rules_grid"],
        "rules_plateau": laws["rules_plateau"],
    }
    entry = section["law_covariance"]
    assert [part["part"] for part in entry["parts"]] == list(published)
    names = [(part["part"], name) for part in entry["parts"] for name in part["names"]]
    assert entry["vector"] == pytest.approx([published[key]["params"][name] for key, name in names])
    matrix = np.asarray(entry["matrix"])
    assert np.allclose(matrix, matrix.T)
    halves = [published[key]["half"][name] for key, name in names]
    assert 1.96 * np.sqrt(np.diag(matrix)) == pytest.approx(halves, rel=1e-6, abs=1e-12)


def test_the_rows_of_the_crossed_grid_keep_the_reference_cell() -> None:
    design, fit = _known_fit()
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    rows = {row["name"]: row for row in section["bins"]["rules_grid"]}
    delta_m = section["shifts"]["delta_M"]["value"]
    assert len(rows) == len(M_BINS) * len(P_BINS)
    reference = rows["mp_1_8"]
    assert (reference["status"], reference["raw"], reference["restored"]) == ("reference", 0.0, -delta_m)
    cell = rows["mp_3_4"]
    assert cell["status"] == "law"
    assert cell["rules"] == [4, 4] and cell["points"] == 20
    assert cell["restored"] == pytest.approx(cell["raw"] - delta_m)
    # The law goes through the cell: it lies exactly on the known surface.
    assert cell["law"] == pytest.approx(cell["raw"], abs=1e-3)
    slices = section["bins"]["rules_slices"]
    assert [row["m_bin"] for row in slices] == [1, 2, 3, 4, 5]
    assert all(row["determined"] for row in slices)
    assert [row["mu_v"] for row in slices] == pytest.approx([0.0, -1.0, -2.0, -3.0, -4.0], abs=0.02)


def test_a_fit_that_gave_nothing_gives_no_laws() -> None:
    design, _ = _known_fit()
    empty = VariableFit(
        variable="P_sync",
        method=METHOD_NONE,
        names=(),
        theta=(),
        se=(),
        covariance=(),
        dropped=(),
        sigma2=None,
        sigma2_covariance=(),
        steps=0,
        rows=0,
        points=0,
        failures=0,
        trials=0,
    )
    section = sync_laws(design, empty, LAYOUT, 10240.0, ASSIGNMENT)
    assert section["status"] == "no_laws"
    assert "capacities" not in section


def test_fatigue_capacity_is_one_word_when_the_first_word_is_below_the_threshold() -> None:
    assert _log_word_root(lambda x: -100.0 - x, marginal_threshold(0.95, SIGMA2)[0]) == 0.0


def test_a_law_that_rises_with_the_length_has_no_fatigue_capacity() -> None:
    # The plateau rises with the length faster than the slices fall: the law never reaches zero.
    assert math.isnan(_log_word_root(lambda x: 1.0 + 0.3 * x, 0.0))
    assert _log_word_root(lambda x: 5.0 - x, 0.0) == pytest.approx(5.0)


def test_the_instruction_capacity_is_the_root_of_the_law_of_the_number_of_rules() -> None:
    design, fit = _known_fit()
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    rows = {row["method"]: row for row in section["capacities"] if row["key"] == "instruction_capacity"}
    slope = section["laws"]["rules_plateau"]["params"]["b"]
    by_law = rows["law"]
    assert math.log2(by_law["value"]) == pytest.approx(-section["alpha"]["value"] / slope, rel=1e-3)
    assert by_law["interval"][0] < by_law["value"] < by_law["interval"][1]
    assert by_law["status"] == "extrapolated"
    # The plateaus fall by one logit per doubling up to sixteen rules: the reserve of the level is not spent.
    assert rows["bins"]["status"] == "beyond_support"
    assert rows["bins"]["lower_bound"] == 16
    assert rows["bins"]["reserve_left"] == pytest.approx(section["alpha"]["value"] - 4.0, abs=0.1)


def test_a_flat_law_of_the_number_of_rules_gives_no_instruction_capacity() -> None:
    design, fit = _known_fit(slope=0.0)
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    by_law = next(
        row
        for row in section["capacities"]
        if row["key"] == "instruction_capacity" and row["method"] == "law"
    )
    assert by_law == {
        "key": "instruction_capacity",
        "level": 0.5,
        "method": "law",
        "value": None,
        "status": "no_slope",
    }


def test_a_root_past_two_to_the_fortieth_rules_is_beyond_the_range() -> None:
    # α = 31 falls by half a logit per doubling: the root lies past 2⁴⁰ rules.
    design, fit = _known_fit(slope=-0.5)
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    by_law = next(
        row
        for row in section["capacities"]
        if row["key"] == "instruction_capacity" and row["method"] == "law"
    )
    assert section["alpha"]["value"] / 0.5 > LOG_RULES_TOP
    assert by_law["status"] == "beyond_range"
    assert by_law["value"] is None


def test_the_level_needs_both_grids() -> None:
    # A single-density measurement: every cell of the crossed grid lies in one column, its slices have one cell.
    design, fit = _known_fit()
    kept = {"mp_2_4"}
    names = [name for name in fit.names if not name.startswith("mp_") or name in kept]
    index = [fit.names.index(name) for name in names]
    section = sync_laws(
        design,
        replace(
            fit,
            names=tuple(names),
            theta=tuple(fit.theta[i] for i in index),
            se=tuple(fit.se[i] for i in index),
            covariance=tuple(tuple(fit.covariance[i][j] for j in index) for i in index),
            sigma2_covariance=(*([0.0] * len(index)), 0.01),
        ),
        LAYOUT,
        10240.0,
        ASSIGNMENT,
    )
    assert section["status"] == "no_laws"
    assert "rules_plateau" in section["law_reasons"]
    assert section["rules_status"] != "measured"


def test_the_slice_curve_of_a_determined_slice_has_its_level() -> None:
    design, fit = _known_fit()
    section = sync_laws(design, fit, LAYOUT, 10240.0, ASSIGNMENT)
    law = section["laws"]["rules_grid"]
    shared = np.array([law["params"][name] for name in ("kappa", "lambda", "omega")])
    level = section["bins"]["rules_slices"][0]["mu_v"] + section["shifts"]["delta_M"]["value"]
    # The level of a slice is the shelf of its curve at the vanishing density: far to the left of the corner.
    value = slice_value(SHARED, np.array([shared[0], shared[1], shared[2]]), level, np.array([-20.0]))[0]
    assert SLICE_LEVEL in SHARED.parameters
    assert value == pytest.approx(level, abs=0.1)
