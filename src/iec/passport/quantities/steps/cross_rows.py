"""The rows of the cells of the grid "number of rules × density" of P_sync: raw, minus the shift, the law, the counts."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

import numpy as np

from iec.passport.fitting.variable_fit import VariableFit
from iec.passport.laws.law_rows import HALF, half_width
from iec.passport.trials.design.folded_design import VariableDesign


def cross_rows(
    design: VariableDesign,
    fit: VariableFit,
    shift: float,
    shift_row: np.ndarray,
    joint: np.ndarray,
    law_at: Callable[[Mapping[str, float]], float],
) -> list[dict[str, Any]]:
    """Return the rows of the cells of the grid, the reference one too, in the order of the design.

    A cell without a coefficient is ``excluded``; the reference cell is ``reference`` with the coefficient zero, whose zero comes from the
    coding alone. ``rules`` and ``density`` are the bounds of the bins of the cell.

    Args:
        design: The folded matrix: the cells of the grid and their centres.
        fit: The fit of the quantity.
        shift: The shift of the grid, subtracted from the coefficients.
        shift_row: The sensitivity of the shift to the coefficients.
        joint: The joint covariance of the coefficients and of the variance of the shift.
        law_at: The law of the grid at a cell, from its centres ``m`` and ``p``.
    """
    names = list(fit.names)
    rule_bounds = {item.number: (item.lower, item.upper) for item in design.axes["M"].bins}
    density_bounds = {item.number: (item.lower, item.upper) for item in design.axes["P"].bins}
    rows: list[dict[str, Any]] = []
    for cell in design.cross:
        point = design.abscissae[cell.name]
        row: dict[str, Any] = {
            "name": cell.name,
            "m_bin": cell.m_bin,
            "p_bin": cell.p_bin,
            "rules": [int(bound) for bound in rule_bounds[cell.m_bin]],
            "density": list(density_bounds[cell.p_bin]),
            "m": point["m"],
            "p": point["p"],
            "trials": cell.trials,
            "failures": cell.failures,
            "requests": cell.points_with_failures,
            "points": cell.points,
        }
        if (cell.m_bin, cell.p_bin) == design.cross_reference:
            rows.append(
                {
                    **row,
                    "status": "reference",
                    "raw": 0.0,
                    "raw_half": 0.0,
                    "restored": -shift,
                    "restored_half": half_width(-shift_row, joint),
                    "law": law_at(point),
                }
            )
            continue
        estimate = fit.coefficient(cell.name)
        if estimate is None:
            rows.append({**row, "status": "excluded"})
            continue
        gradient = -shift_row.copy()
        gradient[names.index(cell.name)] += 1.0
        rows.append(
            {
                **row,
                "status": "law",
                "raw": estimate[0],
                "raw_half": HALF * estimate[1],
                "restored": estimate[0] - shift,
                "restored_half": half_width(gradient, joint),
                "law": law_at(point),
            }
        )
    return rows
