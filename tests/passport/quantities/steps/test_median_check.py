"""The check of the variance by the load against the median request of the data."""

from __future__ import annotations

import numpy as np

from iec.passport.fitting.chain.fit_notes import SPREAD_AGAINST_DATA
from iec.passport.fitting.chain.fit_paths import METHOD_GLMM_HETEROGENEOUS
from iec.passport.fitting.variable_fit import VariableFit
from iec.passport.quantities.steps.median_check import (
    AxisBins,
    Request,
    checked_fit,
    median_comparison,
    spread_against_data,
)


def _requests(worse_share: float) -> list[Request]:
    """Return requests of density bins 1 (reference) and 2 in two cells of the other axes."""
    found = []
    for cell in (1, 2):
        for _ in range(20):
            found.append(Request((cell, 1, cell), 100.0, 10.0))
            found.append(Request((cell, 2, cell), 100.0, 100.0 * worse_share))
    return found


def test_the_median_request_of_a_worse_bin_lies_below_the_reference() -> None:
    comparison = median_comparison(_requests(0.3), 1, 1)
    assert comparison[2] < 0.0


def test_a_bin_against_the_median_request_is_named_and_one_along_it_is_not() -> None:
    axes = {"P": AxisBins(1, {1: "p_bin_1", 2: "p_bin_2"})}
    assert spread_against_data(_requests(0.3), axes, {"p_bin_2": 0.5})[0].startswith("p_bin_2")
    assert spread_against_data(_requests(0.3), axes, {"p_bin_2": -0.5}) == []


def test_requests_with_few_trials_do_not_enter_the_check() -> None:
    few = [Request((1, number, 1), 10.0, 5.0) for number in (1, 2) for _ in range(5)]
    assert spread_against_data(few, {"P": AxisBins(1, {2: "p_bin_2"})}, {"p_bin_2": 1.0}) == []


def _fit(method: str, theta: dict[str, float]) -> VariableFit:
    """A fit of the given method with the given coefficients and nothing else."""
    names = tuple(theta)
    return VariableFit(
        variable="H",
        method=method,
        names=names,
        theta=tuple(theta.values()),
        se=tuple(0.0 for _ in names),
        covariance=tuple(tuple(0.0 for _ in names) for _ in names),
        dropped=(),
        sigma2=1.0,
        sigma2_covariance=(),
        steps=1,
        rows=0,
        points=0,
        failures=0,
        trials=0,
    )


class _Chain:
    """A chain of fits that hands out the given fits in turn and remembers the loads it was given."""

    def __init__(self, *fits: VariableFit) -> None:
        self._fits = list(fits)
        self.loads: list[object] = []

    def fit(self, design: object, run_weight: object, loads: object = None) -> VariableFit:
        self.loads.append(loads)
        return self._fits.pop(0)


def test_both_fits_go_by_the_given_chain() -> None:
    axes = {"P": AxisBins(1, {1: "p_bin_1", 2: "p_bin_2"})}
    loads = {"r1": object()}
    chain = _Chain(
        _fit(METHOD_GLMM_HETEROGENEOUS, {"p_bin_2": 0.5}), _fit("glmm", {"p_bin_2": -0.1})
    )

    found = checked_fit(None, np.ones(1), loads, _requests(0.3), axes, fitter=chain)  # type: ignore[arg-type]

    assert chain.loads == [loads, None]
    assert found.method == "glmm"
    assert found.notes[-1].code == SPREAD_AGAINST_DATA
