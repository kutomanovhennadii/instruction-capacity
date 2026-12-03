"""The section of P_sync in the passport: model VS-MP, laws, level, capacities.

A trial is a word of the reference, a success - the word stands on its place in the answer. The
model is ``η = VS(v, s) + MP(m, p) + b`` with one variance of the request shift for every measured model, so
that their numbers are comparable; the check of the variance against the median request is not applied
here. The cells of a length slice lie on a curve with an own plateau, and the law of the plateau goes
through the plateaus (``laws.plateau_grid.fit_vs_law``).

The second grid is "number of rules × density": a slice is a bin of the number of rules, its cells
stand over ``log₂(p/2⁻¹⁰)``. The form of the slices is chosen between the two-asymptote hyperbola with
a falling line shared by the slices (``shared_line_hyperbolic``) and the binary exponential by the smallest
``QAIC``, and the law of the number of rules goes through the plateaus of the determined slices over
``log₂ m``. The shift of the first grid ``δ_VS`` is the law of its plateaus at the zero of its axis, the shift of
the second one ``δ_M`` the law of its plateaus at one rule; the level is ``α = δ_VS + δ_M``. The
instruction capacity is the number of rules at which ``α + [M(m) − M(1)]`` reaches zero by the law of
the number of rules, and by the walk along the plateaus of the slices; by the law it is none when that law does not fall over its slices
within its 95% interval, and "more than 10¹²" when its root lies past ``2⁴⁰`` rules. The fatigue capacity is
by the full law of the length grid at one rule and the vanishing density. Errors are by the delta method over the coefficients of the
fit; the parameters of the laws are published with their covariance, ``law_covariance``.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from typing import Any

import numpy as np
from scipy.optimize import brentq

from iec.passport.fitting.chain.fit_paths import METHOD_NONE
from iec.passport.fitting.variable_fit import VariableFit, VariableFitter
from iec.passport.laws.block_choice import BlockLaw, LawStack, law_entry
from iec.passport.laws.forms.law_assignment import LawAssignment
from iec.passport.laws.gls_tools import STATUS_MEASURED
from iec.passport.laws.grid_slices import SliceLaw, slice_entry, slice_value
from iec.passport.laws.law_rows import (
    LEVEL,
    LEVEL_THRESHOLD,
    fit_summary,
    half_width,
    joint_covariance,
)
from iec.passport.laws.plateau_grid import fit_grid_law, fit_vs_law, vs_curve
from iec.passport.quantities.steps.bins_walk import capacity_by_bin_walk
from iec.passport.quantities.steps.cell_rows import cell_rows
from iec.passport.quantities.steps.cross_rows import cross_rows
from iec.passport.quantities.steps.law_capacity import (
    beyond_range_row,
    no_slope_row,
    root_capacity_row,
)
from iec.passport.quantities.steps.section_fit import SectionFit, light_design
from iec.passport.quantities.steps.spread_bounds import with_spread_bounds
from iec.passport.trials.design.folded_design import VariableDesign, build_design
from iec.passport.trials.layout.bin_layout import REFERENCE_TOTAL_WORDS, BinLayout
from iec.passport.trials.place_trials import PointTrials

#: The zero of the logarithm of the density: ``u = log₂(p/P_ZERO) ≥ 0``.
P_ZERO = 2.0**-10
#: The end of the search of the instruction capacity: past ``2⁴⁰`` rules it is written «more than 10¹²».
LOG_RULES_TOP = 40.0
#: The end of the search of a word number: ``2⁴⁰`` words.
_LOG_WORDS_TOP = 40.0
#: Status of a section whose fit or laws gave nothing.
STATUS_NO_LAWS = "no_laws"
#: The symbols of the abscissae of the chosen laws in their formulas.
_SYMBOLS = {"grid_plateau": "log₂(v/20)", "rules_plateau": "log₂ m"}


def sync_design(
    points: Sequence[PointTrials], layout: BinLayout, weights: Mapping[str, float]
) -> VariableDesign:
    """Return the folded matrix of model VS-MP: the cells of the length grid and the cells m × p.

    Args:
        points: The trials of the points.
        layout: The bin layout of the passport.
        weights: The request weights by the cube ``V × P × M``.
    """
    return build_design(points, "P_sync", layout, weights)


def _log_word_root(word_logit: Callable[[float], float], threshold: float) -> float:
    """Return ``log₂`` of the word at which the full law of the grid reaches the threshold.

    A law that rises with the length faster than its slices fall never reaches it: ``nan``.

    Args:
        word_logit: The logit of the median request at ``log₂ s`` of ``v = s`` words.
        threshold: The logit of the median request at the level of the capacity.

    Returns:
        The root, or ``nan`` when the law stays above the threshold up to ``2⁴⁰`` words.
    """
    if word_logit(0.0) <= threshold:
        return 0.0
    if word_logit(_LOG_WORDS_TOP) >= threshold:
        return math.nan
    return float(brentq(lambda x: word_logit(x) - threshold, 0.0, _LOG_WORDS_TOP, xtol=1e-10))


def _rule_count_root(law: BlockLaw, params: np.ndarray, alpha: float) -> float:
    """Return ``log₂ m`` at which ``α + [M(m) − M(1)]`` reaches the threshold; ``nan`` - past ``2⁴⁰`` rules.

    Args:
        law: The law of the number of rules over ``log₂ m``.
        params: Its parameters.
        alpha: The level.
    """
    start = law.shift(params)

    def logit(x: float) -> float:
        """Return the logit of the median request above the threshold at ``m = 2^x`` rules."""
        return alpha + float(law.value(x, params)[0]) - start - LEVEL_THRESHOLD

    if logit(0.0) <= 0.0:
        return 0.0
    if logit(LOG_RULES_TOP) > 0.0:
        return math.nan
    return float(brentq(logit, 0.0, LOG_RULES_TOP, xtol=1e-12))


def sync_fit(
    points: Sequence[PointTrials], layout: BinLayout, weights: Mapping[str, float]
) -> SectionFit:
    """Fit P_sync over the trials of the answered points with one variance of the request shift.

    Args:
        points: The trials of the points.
        layout: The bin layout of the passport.
        weights: The request weights by the cube ``V × P × M``.
    """
    design = sync_design(points, layout, weights)
    run_weight = np.array([weights[key] for key in design.point_keys], dtype=float)
    fit = VariableFitter().fit(design, run_weight, None)
    return SectionFit(light_design(design), fit, float(max(point.D * point.n for point in points)))


def sync_from_fit(
    section: SectionFit, layout: BinLayout, assignment: LawAssignment
) -> dict[str, Any]:
    """Compute the section of P_sync over its first stage: the laws, the level, the capacities."""
    assert isinstance(section.design, VariableDesign) and section.support is not None
    laws = sync_laws(section.design, section.fit, layout, section.support, assignment)
    return with_spread_bounds(laws, layout)


def sync_section(
    points: Sequence[PointTrials],
    layout: BinLayout,
    weights: Mapping[str, float],
    assignment: LawAssignment,
) -> dict[str, Any]:
    """Compute the section of P_sync over the trials of the answered points.

    Args:
        points: The trials of the points.
        layout: The bin layout of the passport.
        weights: The request weights by the cube ``V × P × M``.
        assignment: The forms of the laws of the passport.

    Returns:
        The section: ``model``, ``weights``, ``fit``, ``status``, ``laws``, ``shifts``, ``alpha``,
        ``capacities``, ``bins``. Without a fit or without a law ``status`` is ``no_laws`` and
        only the facts of the fit are given.
    """
    return sync_from_fit(sync_fit(points, layout, weights), layout, assignment)


def sync_laws(
    design: VariableDesign,
    fit: VariableFit,
    layout: BinLayout,
    support: float,
    assignment: LawAssignment,
) -> dict[str, Any]:
    """Compute the section of P_sync over a fit of model VS-MP.

    Args:
        design: The folded matrix of the model.
        fit: Its fit.
        layout: The bin layout of the passport.
        support: The longest text of the measurement, in words.
        assignment: The forms of the laws of the passport.

    Returns:
        The section, as :func:`sync_section`. A block without a law leaves the section without
        laws: ``law_reasons`` names the block and the reason.
    """
    section: dict[str, Any] = {
        "model": "VS-MP",
        "weights": "V x P x M",
        "fit": fit_summary(fit),
        "status": STATUS_NO_LAWS,
    }
    if fit.method == METHOD_NONE:
        return section
    names = list(fit.names)
    theta = dict(zip(names, fit.theta, strict=True))
    joint = joint_covariance(fit)
    size = len(names)
    sigma = joint[:size, :size]
    grid = fit_vs_law(
        theta,
        sigma,
        names,
        design.abscissae,
        layout,
        assignment.forms_of("P_sync", "grid_slices"),
        assignment.forms_of("P_sync", "grid_plateau"),
    )
    rule_bins = {item.number: (int(item.lower), int(item.upper)) for item in design.axes["M"].bins}
    rules = fit_grid_law(
        theta,
        sigma,
        names,
        design.abscissae,
        assignment.forms_of("P_sync", "rules_slices"),
        assignment.forms_of("P_sync", "rules_plateau"),
        prefix="mp_",
        bin_key="m_bin",
        bounds=rule_bins,
        bounds_key="rules",
        x_of=lambda point: math.log2(point["p"] / P_ZERO),
        u_of=lambda point: math.log2(point["m"]),
        at_infinity=False,
    )
    section["grid_status"] = grid["status"]
    section["rules_status"] = rules["status"]
    reasons: dict[str, str] = {}
    if grid["status"] != STATUS_MEASURED:
        reasons["grid_plateau"] = grid.get("plateau_reason", grid["status"])
    if rules["status"] != STATUS_MEASURED:
        reasons["rules_plateau"] = rules.get("plateau_reason", rules["status"])
    if reasons:
        section["law_reasons"] = reasons
        return section
    plateau: BlockLaw = grid["plateau"]
    slice_law: SliceLaw = grid["slice_law"]
    rules_plateau: BlockLaw = rules["plateau"]
    rules_law: SliceLaw = rules["slice_law"]
    stack = LawStack(
        {
            "slices": (grid["slices_params"], grid["slices_rows"]),
            "plateau": (plateau.params, plateau.rows),
            "rules_slices": (rules["slices_params"], rules["slices_rows"]),
            "rules_plateau": (rules_plateau.params, rules_plateau.rows),
        }
    )
    part_names = {
        "slices": slice_law.shared_names,
        "plateau": plateau.form.parameters,
        "rules_slices": rules_law.shared_names,
        "rules_plateau": rules_plateau.form.parameters,
    }

    def plateau_shift(vector: np.ndarray) -> float:
        """Return the shift ``δ_VS`` from a vector of the stack."""
        return plateau.shift(stack.part(vector, "plateau"))

    def rules_shift(vector: np.ndarray) -> float:
        """Return the shift ``δ_M``, the plateau of one rule, from a vector of the stack."""
        return rules_plateau.shift(stack.part(vector, "rules_plateau"))

    def level(vector: np.ndarray) -> float:
        """Return the level ``α = δ_VS + δ_M`` from a vector of the stack."""
        return plateau_shift(vector) + rules_shift(vector)

    def word_logit(vector: np.ndarray, log_s: float) -> float:
        """Return the logit of the median request at word ``s`` of ``v = s`` words and one rule."""
        u = max(log_s - math.log2(REFERENCE_TOTAL_WORDS), 0.0)
        surface = vs_curve(
            slice_law.form,
            stack.part(vector, "slices"),
            plateau.form,
            stack.part(vector, "plateau"),
            np.array([[log_s, u]], dtype=float),
        )[0]
        return float(surface) + rules_shift(vector)

    def fatigue(vector: np.ndarray) -> float:
        """Return ``log₂`` of the word at which the full law at one rule reaches the threshold."""
        return _log_word_root(lambda x: word_logit(vector, x), LEVEL_THRESHOLD)

    def instruction(vector: np.ndarray) -> float:
        """Return ``log₂`` of the instruction capacity by the law of the number of rules."""
        return _rule_count_root(rules_plateau, stack.part(vector, "rules_plateau"), level(vector))

    shift_rows = {
        "plateau": stack.gradient(plateau_shift),
        "rules_plateau": stack.gradient(rules_shift),
    }
    alpha = level(stack.vector)
    support_rules = float(max(item.upper for item in design.axes["M"].bins))
    top = float(rules_plateau.x.max())

    def fall(vector: np.ndarray) -> float:
        """Return the fall of the law of the number of rules from one rule to its last slice."""
        params = stack.part(vector, "rules_plateau")
        return float(rules_plateau.value(top, params)[0]) - rules_plateau.shift(params)

    if fall(stack.vector) + half_width(stack.gradient(fall), joint) < 0.0:
        law_row = (
            beyond_range_row("instruction_capacity")
            if math.isnan(instruction(stack.vector))
            else root_capacity_row("instruction_capacity", instruction, stack, joint, support_rules)
        )
    else:
        law_row = no_slope_row("instruction_capacity")
    plateau_rows = [
        (2.0 ** float(row["u"]), float(row["mu_v"])) for row in rules["slices"] if row["determined"]
    ]
    capacities = [
        law_row,
        {
            "key": "instruction_capacity",
            "level": LEVEL,
            "method": "bins",
            **capacity_by_bin_walk(plateau_rows, 0.0, alpha - LEVEL_THRESHOLD),
        },
        root_capacity_row("fatigue_capacity_words", fatigue, stack, joint, support),
    ]
    delta_vs, delta_m = plateau.shift(), rules_plateau.shift()
    section.update(
        {
            "status": STATUS_MEASURED,
            "laws": {
                "grid": slice_entry(slice_law, grid["slices_rows"], joint, "ℓ"),
                "grid_plateau": law_entry(plateau, joint, _SYMBOLS["grid_plateau"]),
                "rules_grid": slice_entry(rules_law, rules["slices_rows"], joint, "log₂(p/2⁻¹⁰)"),
                "rules_plateau": law_entry(rules_plateau, joint, _SYMBOLS["rules_plateau"]),
            },
            "shifts": {
                "delta_VS": {"value": delta_vs, "half": half_width(shift_rows["plateau"], joint)},
                "delta_M": {"value": delta_m, "half": half_width(shift_rows["rules_plateau"], joint)},
            },
            "alpha": {"value": alpha, "half": half_width(stack.gradient(level), joint)},
            "law_covariance": stack.covariance_entry(part_names, joint),
            "capacities": capacities,
            "reference_cell": list(design.cross_reference or ()),
            "bins": {
                "grid": cell_rows(
                    design,
                    fit,
                    delta_vs,
                    shift_rows["plateau"],
                    joint,
                    lambda cell, point: float(
                        vs_curve(
                            slice_law.form,
                            grid["slices_params"],
                            plateau.form,
                            plateau.params,
                            np.array([[math.log2(point["x"]), point["u"]]]),
                        )[0]
                    ),
                ),
                "slices": grid["slices"],
                "rules_grid": cross_rows(
                    design,
                    fit,
                    delta_m,
                    shift_rows["rules_plateau"],
                    joint,
                    lambda point: float(
                        slice_value(
                            rules_law.form,
                            rules["slices_params"],
                            float(rules_plateau.value(math.log2(point["m"]))[0]),
                            np.array([math.log2(point["p"] / P_ZERO)]),
                        )[0]
                    ),
                ),
                "rules_slices": rules["slices"],
            },
        }
    )
    return section
