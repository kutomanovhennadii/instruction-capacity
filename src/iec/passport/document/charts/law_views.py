"""The curves and the labels of the laws of the blocks, by the forms the data chose.

A figure draws a law with the form that the section chose for its block among the candidates of the
assignment of forms (``config/passport_laws.yaml``, ``laws.block_choice``) and with the parameters
that the section publishes: the figures have no formulas of their own. A view of a block finds the
chosen form by its name among the candidates of the block, maps the published parameters onto the
vector of the form, gives the form its abscissa - the logarithm of the load or the load itself - and
writes the label with the numbers of the law, as the text of the passport writes its numbers. The
registries give the view of a block by the pair of its quantity and its name in the assignment.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any, TypeVar

import numpy as np

from iec.infrastructure.exceptions import ContractViolationError
from iec.passport.document.number_text import number, parameter
from iec.passport.laws.block_choice import form_parameters
from iec.passport.laws.forms.law_form import LawForm
from iec.passport.laws.forms.linear_forms import LinearForm
from iec.passport.laws.grid_slices import published_shared, slice_value

#: Error code of a block of the plan of the figures that no view draws.
FIGURE_VIEW_UNKNOWN = "FIGURE_VIEW_UNKNOWN"
#: The zero of the logarithm of the density.
P_ZERO = 2.0**-10
#: The shortest text of the bench, in words: the zero of the logarithm of the length.
REFERENCE_WORDS = 20.0
#: The names of the forms in the labels.
FORM_LABELS = {
    "linear": "line",
    "slanted_hyperbolic": "slanted hyperbola",
    "asymptotic_hyperbolic": "two-asymptote hyperbola",
    "shared_line_hyperbolic": "two-asymptote hyperbola",
    "two_slope_hyperbolic": "two-slope hyperbola",
    "binary_exponential": "binary exponential",
    "saturation": "saturation",
    "hyperbolic": "hyperbola",
    "exponential": "exponential",
    "logarithmic": "logarithmic law",
    "log_linear_load": "logarithm plus line",
}

Curve = Callable[[np.ndarray], np.ndarray]
ViewT = TypeVar("ViewT")


@dataclass(frozen=True, slots=True, eq=False)
class AxisView:
    """The bins of an axis and its law: what a figure of the axis draws.

    ``rows`` - the bins; ``curve`` - the law; ``label`` - its label; ``grid`` - the abscissae of the
    curve; ``shift`` - the shift of the axis; ``name`` - the axis in the title; ``xlabel`` - the label
    of the abscissa; ``log_x`` - a binary logarithmic abscissa.
    """

    rows: Sequence[Mapping[str, Any]]
    curve: Curve
    label: str
    grid: np.ndarray
    shift: float
    name: str
    xlabel: str
    log_x: bool = True


@dataclass(frozen=True, slots=True, eq=False)
class SliceView:
    """The cells of a grid by slices, after the correction, and the curves of its determined slices.

    ``cells`` - the points ``(x, value, half-width)`` of every slice, by its number; ``names`` - the label of every slice;
    ``curves`` - the curve of a determined slice over ``x`` after the correction; ``grids`` - the abscissae of the curves;
    ``label`` - the label of the law of the slices; ``shift`` - the shift of the grid; ``joined`` - whether the points of a slice are
    joined by a line; ``xlabel`` - the label of the abscissa; ``title`` - what the points are in the title.
    """

    cells: Mapping[int, Sequence[tuple[float, float, float]]]
    names: Mapping[int, str]
    curves: Mapping[int, Curve]
    grids: Mapping[int, np.ndarray]
    label: str
    shift: float
    joined: bool
    xlabel: str
    title: str


@dataclass(frozen=True, slots=True, eq=False)
class PlateauView:
    """The levels of the determined slices after the correction, the law of the levels and what a slice without a level holds.

    ``load`` - the abscissae of the determined slices; ``levels`` and ``halves`` - their levels after the correction and own
    half-widths; ``lost`` - the abscissae of the slices that are not determined; ``curve`` - the law after the correction;
    ``grid`` - its abscissae; ``shift`` - the shift; ``note`` - a line under the points.
    """

    load: Sequence[float]
    levels: Sequence[float]
    halves: Sequence[float]
    lost: Sequence[float]
    curve: Curve
    label: str
    grid: np.ndarray
    shift: float
    xlabel: str
    title: str
    note: str = ""


def chosen_form(law: Mapping[str, Any], forms: Sequence[LawForm]) -> tuple[LawForm, np.ndarray]:
    """Return the form a law chose among the candidates of its block and its parameters.

    The line taken when no candidate converged is the line of the collection.

    Args:
        law: The published law: ``law_form`` and ``params``.
        forms: The candidate forms of the block.
    """
    form = next((form for form in forms if form.name == law["law_form"]), LinearForm())
    return form, form_parameters(law, form)


def law_label(law: Mapping[str, Any], form: LawForm) -> str:
    """Return the label of a law: its form, its parameters and its ``χ²``."""
    params = ", ".join(f"{name} = {parameter(float(law['params'][name]))}" for name in form.parameters)
    return f"{FORM_LABELS.get(form.name, form.name)}: {params}; χ² = {number(float(law['chi2']), digits=1)}"


def axis_grid(rows: Sequence[Mapping[str, Any]], low: float | None = None) -> np.ndarray:
    """Return the abscissae of a law curve: from the zero of the axis or the first bin, if it is
    further left, to the last.

    Args:
        rows: The rows of the bins of the axis.
        low: The zero of the axis, or ``None``.
    """
    centers = [float(row["center"]) for row in rows if "raw" in row]
    return np.geomspace(min(centers) if low is None else min(low, *centers), max(centers), 300)


def _axis_view(
    section: Mapping[str, Any],
    forms: Sequence[LawForm],
    law_key: str,
    bins_key: str,
    abscissa: Callable[[np.ndarray], np.ndarray],
    shift: float,
    name: str,
    xlabel: str,
    low: float | None,
) -> AxisView:
    """Return the view of an axis whose law goes over ``abscissa`` of the load of its bins."""
    law = section["laws"][law_key]
    form, params = chosen_form(law, forms)
    rows = section["bins"][bins_key]
    return AxisView(
        rows=rows,
        curve=lambda load: form.value(params, abscissa(np.asarray(load, dtype=float))),
        label=law_label(law, form),
        grid=axis_grid(rows, low),
        shift=shift,
        name=name,
        xlabel=xlabel,
    )


def rule_density(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the density of H: its law over ``log₂(p/2⁻¹⁰)``."""
    return _axis_view(
        section, forms, "density", "P", lambda p: np.log2(p / P_ZERO),
        float(section["shifts"]["mu_P"]["value"]), "replacement density",
        "p = m/D: replacement density (centre of mass of the bin)", None,
    )


def rule_table(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the number of rules of H: its law over ``log₂ m``."""
    return _axis_view(
        section, forms, "table_size", "M", np.log2, float(section["shifts"]["lambda_M"]["value"]),
        "number of rules", "m: number of rules (centre of mass of the bin)", 1.0,
    )


def rule_position(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the rule number of H: its law over ``log₂ r``."""
    return _axis_view(
        section, forms, "rule_position", "R", np.log2,
        float(section["shifts"]["lambda_R"]["value"]), "rule number",
        "r: rule number in the list (centre of mass of the bin)", 1.0,
    )


def background_length(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the length of F: its law over ``log₂(v/20)``."""
    return _axis_view(
        section, forms, "V", "V", lambda v: np.log2(v / REFERENCE_WORDS),
        float(section["laws"]["V"]["at_20"]), "text length",
        "v = D·n: text length, words (centre of mass of the bin)", REFERENCE_WORDS,
    )


def background_share(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the share of the answer of F: its law over ``q = s/v`` on a linear abscissa."""
    share = section["laws"]["q"]
    form, params = chosen_form(share, forms)
    return AxisView(
        rows=section["bins"]["q"],
        curve=lambda q: form.value(params, np.asarray(q, dtype=float)),
        label=f"{law_label(share, form)}; at q = 0 {number(float(share['at_0']))}",
        grid=np.linspace(0.05, 1.0, 100) if form.name in ("hyperbolic", "logarithmic") else np.linspace(0.0, 1.0, 100),
        shift=float(share["at_0"]),
        name="share of the answer",
        xlabel="q = s/v: share of the answer written",
        log_x=False,
    )


def background_density(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the density of F: its law over ``log₂(p/2⁻¹⁰)``, the top of its hill the shift."""
    density = section["laws"]["P"]
    view = _axis_view(
        section, forms, "P", "P", lambda p: np.log2(p / P_ZERO), float(density["at_top"]),
        "replacement density", "p = m/D: replacement density (centre of mass of the bin)", P_ZERO,
    )
    label = (
        f"{view.label}; the top at p = {number(float(density['p_top']), digits=4)} is "
        f"{number(float(density['at_top']))}"
    )
    return AxisView(view.rows, view.curve, label, view.grid, view.shift, view.name, view.xlabel)


def background_rules(section: Mapping[str, Any], forms: Sequence[LawForm]) -> AxisView:
    """Return the number of rules of F: its law over ``log₂ m``."""
    return _axis_view(
        section, forms, "M", "M", np.log2, float(section["shifts"]["M(1)"]["value"]),
        "number of rules", "m: number of rules (centre of mass of the bin)", 1.0,
    )


def _slice_label(law: Mapping[str, Any], form: LawForm) -> str:
    """Return the label of the law of slices: its form and its shared parameters."""
    params = ", ".join(f"{name} = {parameter(float(value), digits=3)}" for name, value in law["params"].items())
    return f"{FORM_LABELS.get(form.name, form.name)} of a slice: {params}, every slice its own level μ"


def _slice_curves(
    law: Mapping[str, Any],
    forms: Sequence[LawForm],
    levels: Mapping[int, float],
    shift: float,
    abscissa: Curve,
) -> tuple[dict[int, Curve], LawForm]:
    """Return the curve of every slice of the given level by the form the law of the slices chose, after the correction."""
    form = next(item for item in forms if item.name == law["law_form"])
    shared = published_shared(law, form)

    def curve_of(level: float) -> Curve:
        """Return the curve of a slice of a level, minus the shift of the grid."""
        return lambda load: slice_value(form, shared, level, abscissa(np.asarray(load, dtype=float))) - shift

    return {number: curve_of(level) for number, level in levels.items()}, form


def _grid_cells(rows: Sequence[Mapping[str, Any]], key: str, x_key: str) -> dict[int, list[tuple[float, float, float]]]:
    """Return the cells of a grid by its slices: the abscissa, the value after the correction, the own half-width."""
    cells: dict[int, list[tuple[float, float, float]]] = {}
    for row in rows:
        if "raw" in row:
            cells.setdefault(int(row[key]), []).append(
                (float(row[x_key]), float(row["restored"]), float(row["raw_half"]))
            )
    return {number: sorted(points) for number, points in cells.items()}


def _length_slices(
    section: Mapping[str, Any], forms: Sequence[LawForm], shift: float, levels: Mapping[int, float]
) -> SliceView:
    """Return the slices of a length grid, every determined slice at its level in the coding of the fit."""
    rows = section["bins"]["grid"]
    cells = _grid_cells(rows, "v_bin", "x")
    names = {
        int(row["v_bin"]): f"text {row['words'][0]}–{row['words'][1]} words" for row in rows if "raw" in row
    }
    law = section["laws"]["grid"]
    curves, form = _slice_curves(law, forms, levels, shift, np.log2)
    grids = {
        number: np.geomspace(1.0, max(x for x, _, _ in cells[number]) * 1.2, 200)
        for number in curves
        if number in cells
    }
    return SliceView(
        cells=cells,
        names=names,
        curves={number: curve for number, curve in curves.items() if number in grids},
        grids=grids,
        label=_slice_label(law, form),
        shift=shift,
        joined=True,
        xlabel="s: word number by the reference (centre of mass of the cell)",
        title="cells by length slices",
    )


def sync_slices(section: Mapping[str, Any], forms: Sequence[LawForm]) -> SliceView:
    """Return the determined slices of P_sync, every one at its level in the coding of the fit."""
    shift = float(section["shifts"]["delta_VS"]["value"])
    levels = {
        int(row["v_bin"]): float(row["mu_v"]) + shift
        for row in section["bins"]["slices"]
        if row.get("determined")
    }
    return _length_slices(section, forms, shift, levels)


def rule_slices(section: Mapping[str, Any], forms: Sequence[LawForm]) -> SliceView:
    """Return the determined slices of H, every one at its level in the coding of the fit."""
    shift = float(section["shifts"]["mu_0"]["value"])
    levels = {
        int(row["v_bin"]): float(row["mu_v"])
        for row in section["bins"]["slices"]
        if row.get("determined")
    }
    return _length_slices(section, forms, shift, levels)


def rules_slices(section: Mapping[str, Any], forms: Sequence[LawForm]) -> SliceView:
    """Return the slices of the number of rules of P_sync over the density, the determined ones with their curves."""
    shift = float(section["shifts"]["delta_M"]["value"])
    rows = section["bins"]["rules_grid"]
    cells = _grid_cells(rows, "m_bin", "p")
    names = {
        int(row["m_bin"]): (
            "1 rule" if row["rules"] == [1, 1] else f"{row['rules'][0]}–{row['rules'][1]} rules"
        )
        for row in rows
    }
    levels = {
        int(row["m_bin"]): float(row["mu_v"]) + shift
        for row in section["bins"]["rules_slices"]
        if row.get("determined")
    }
    law = section["laws"]["rules_grid"]
    curves, form = _slice_curves(law, forms, levels, shift, lambda p: np.log2(p / P_ZERO))
    grids = {
        number: np.geomspace(min(x for x, _, _ in cells[number]) / 2.0, 1.0, 200)
        for number in curves
        if number in cells
    }
    return SliceView(
        cells=cells,
        names=names,
        curves={number: curve for number, curve in curves.items() if number in grids},
        grids=grids,
        label=_slice_label(law, form),
        shift=shift,
        joined=False,
        xlabel="p = m/D: replacement density (centre of mass of the bin)",
        title="cells by slices of the number of rules",
    )


def _plateau_view(
    law: Mapping[str, Any],
    forms: Sequence[LawForm],
    rows: Sequence[Mapping[str, Any]],
    shift: float,
    levels_are_raw: bool,
    load_of: Callable[[float], float],
    abscissa: Curve,
    half_of: Callable[[Mapping[str, Any]], float],
    xlabel: str,
    title: str,
    low: float,
    note: str = "",
) -> PlateauView:
    """Return the levels of the slices of a grid after the correction and the law of the levels."""
    form, params = chosen_form(law, forms)
    determined = [row for row in rows if row.get("determined")]
    load = [load_of(float(row["u"])) for row in determined]
    top = max(load) * 1.3 if load else 2.0 * low
    return PlateauView(
        load=load,
        levels=[float(row["mu_v"]) - (shift if levels_are_raw else 0.0) for row in determined],
        halves=[half_of(row) for row in determined],
        lost=[load_of(float(row["u"])) for row in rows if not row.get("determined")],
        curve=lambda x: form.value(params, abscissa(np.asarray(x, dtype=float))) - shift,
        label=law_label(law, form),
        grid=np.geomspace(low, top, 300),
        shift=shift,
        xlabel=xlabel,
        title=title,
        note=note,
    )


def sync_plateau(section: Mapping[str, Any], forms: Sequence[LawForm]) -> PlateauView:
    """Return the plateaus of P_sync over the text length: the levels and the law of the plateau, minus the shift of the grid."""
    return _plateau_view(
        section["laws"]["grid_plateau"],
        forms,
        section["bins"]["slices"],
        float(section["shifts"]["delta_VS"]["value"]),
        False,
        lambda u: REFERENCE_WORDS * 2.0**u,
        lambda v: np.log2(v / REFERENCE_WORDS),
        lambda row: 1.96 * float(row["se_fit"]),
        "v = D·n: text length, words",
        "levels of the length slices",
        REFERENCE_WORDS,
    )


def rule_plateau(section: Mapping[str, Any], forms: Sequence[LawForm]) -> PlateauView:
    """Return the levels of the slices of H over the text length, minus the shift of the grid."""
    return _plateau_view(
        section["laws"]["grid_plateau"],
        forms,
        section["bins"]["slices"],
        float(section["shifts"]["mu_0"]["value"]),
        True,
        lambda u: REFERENCE_WORDS * 2.0**u,
        lambda v: np.log2(v / REFERENCE_WORDS),
        lambda row: float(row["half"]),
        "v = D·n: text length, words",
        "levels of the length slices",
        REFERENCE_WORDS,
    )


def rules_plateau(section: Mapping[str, Any], forms: Sequence[LawForm]) -> PlateauView:
    """Return the plateaus of P_sync over the number of rules, zero at one rule, with the composition of the level."""
    shifts = section["shifts"]
    delta_vs, delta_m = float(shifts["delta_VS"]["value"]), float(shifts["delta_M"]["value"])
    note = (
        f"α = δ_VS + δ_M = {number(delta_vs)} + {number(delta_m)} = "
        f"{number(float(section['alpha']['value']))}"
    )
    return _plateau_view(
        section["laws"]["rules_plateau"],
        forms,
        section["bins"]["rules_slices"],
        delta_m,
        False,
        lambda u: 2.0**u,
        np.log2,
        lambda row: 1.96 * float(row["se_fit"]),
        "m: number of rules",
        "plateaus of the slices of the number of rules",
        1.0,
        note,
    )


#: The views of the axes by the pair «quantity, block» of the assignment of forms.
AXIS_VIEWS: Mapping[tuple[str, str], Callable[[Mapping[str, Any], Sequence[LawForm]], AxisView]] = {
    ("H", "density"): rule_density,
    ("H", "table_size"): rule_table,
    ("H", "rule_position"): rule_position,
    ("F", "length"): background_length,
    ("F", "answer_share"): background_share,
    ("F", "density"): background_density,
    ("F", "table_size"): background_rules,
}
#: The views of the slices of a grid by the pair «quantity, block».
SLICE_VIEWS: Mapping[tuple[str, str], Callable[[Mapping[str, Any], Sequence[LawForm]], SliceView]] = {
    ("P_sync", "grid_slices"): sync_slices,
    ("P_sync", "rules_slices"): rules_slices,
    ("H", "grid_slices"): rule_slices,
}
#: The views of the plateaus of the slices by the pair «quantity, block».
PLATEAU_VIEWS: Mapping[
    tuple[str, str], Callable[[Mapping[str, Any], Sequence[LawForm]], PlateauView]
] = {
    ("P_sync", "grid_plateau"): sync_plateau,
    ("P_sync", "rules_plateau"): rules_plateau,
    ("H", "grid_plateau"): rule_plateau,
}


def known_view(views: Mapping[tuple[str, str], ViewT], quantity: str, block: str) -> ViewT:
    """Return the view of a block from a registry.

    Args:
        views: The registry: ``AXIS_VIEWS``, ``SLICE_VIEWS`` or ``PLATEAU_VIEWS``.
        quantity: The quantity.
        block: The block in the assignment of forms.

    Raises:
        ContractViolationError: ``FIGURE_VIEW_UNKNOWN`` - the registry has no view of the block.
    """
    view = views.get((quantity, block))
    if view is None:
        raise ContractViolationError(
            f"no figure draws the block '{block}' of {quantity}", error_code=FIGURE_VIEW_UNKNOWN
        )
    return view
