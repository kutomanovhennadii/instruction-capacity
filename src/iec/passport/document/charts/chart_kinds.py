"""The kinds of the figures of the passport behind one interface.

A kind names and draws the figures of one entry of the plan of a quantity: the bins of an axis with its
law, the cells of a grid by its slices with the curve of every determined slice, the levels of the
slices with the law of the level, all after the shift correction, and the variance of the request shift
by the groups of the three axes with its approximations. The curves and the labels come
from the views of the blocks (``law_views``) and from the drawings of the spread (``law_drawings``), the
frame from ``chart_frame``. The registry ``CHART_KINDS`` gives a kind by its name in the plan.

On an axis the whiskers are the own error of a bin, ±1.96·√q (the quasi-variance); a reference bin has
one too, its zero comes from the coding alone. On the cells of the grid the whiskers are ±1.96·SE of the
coefficient. An open point is the reference bin or a cell of a slice without a level, a diamond is a bin
outside the law, an open triangle is a slice without a level.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.transforms import blended_transform_factory  # noqa: E402

from iec.passport.document.charts.chart_frame import CURVE, finish  # noqa: E402
from iec.passport.document.charts.figure_plan import FigureEntry  # noqa: E402
from iec.passport.document.charts.law_views import (  # noqa: E402
    AXIS_VIEWS,
    PLATEAU_VIEWS,
    SLICE_VIEWS,
    AxisView,
    PlateauView,
    SliceView,
    known_view,
)
from iec.passport.document.law_drawings import SPREAD_SYMBOLS, spread_drawing  # noqa: E402
from iec.passport.document.number_text import number  # noqa: E402
from iec.passport.laws.forms.law_assignment import LawAssignment  # noqa: E402

#: The titles of the quantities.
TITLES = {
    "P_sync": "P_sync: a word of the text stands on its place",
    "H": "H: a rule word on its place is replaced correctly",
    "F": "F: no misfire on a background word",
}
#: The marks of the bins of an axis by their status.
BIN_STYLES: Mapping[str, Mapping[str, Any]] = {
    "law": dict(fmt="o", color="black", ms=5, label="bin of the law"),
    "reference": dict(fmt="o", color="black", mfc="white", ms=7, label="reference bin"),
    "outlier": dict(
        fmt="D",
        color="#D55E00",
        mfc="white",
        ms=6,
        label="outside the law: an outlier beyond three sigma",
    ),
}
#: The axes of the figures of the spread: the letter, the name in the title, the label of the abscissa.
SPREAD_FIGURE_AXES = (
    ("V", "text length", "v = D·n: text length, words (centre of the group)"),
    ("P", "replacement density", "p = m/D: replacement density (centre of the group)"),
    ("M", "number of rules", "m: number of rules (centre of the group)"),
)


class ChartKind(Protocol):
    """A kind of figure: the names of the figures of a plan entry and their drawing."""

    def names(self, entry: FigureEntry, section: Mapping[str, Any]) -> list[str]:
        """Return the names of the figures of the entry, without the extension."""
        ...

    def draw(
        self,
        entry: FigureEntry,
        quantity: str,
        section: Mapping[str, Any],
        assignment: LawAssignment,
        head: str,
        folder: Path,
    ) -> list[Path]:
        """Draw the figures of the entry into the folder and return their paths."""
        ...


def _state(shift: float) -> str:
    """Return the state of a figure in its title: the shift subtracted."""
    return f"after the correction: the shift {number(shift)} is subtracted"


def _draw_axis(view: AxisView, title: str, out: Path) -> None:
    """Draw the bins of an axis and its law minus the shift of the axis."""
    fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
    points = sorted((row for row in view.rows if "raw" in row), key=lambda row: row["center"])
    ax.plot(
        [row["center"] for row in points],
        [row["raw"] - view.shift for row in points],
        color="#999999",
        lw=0.9,
        zorder=2,
    )
    for status, style in BIN_STYLES.items():
        chosen = [row for row in points if row["status"] == status]
        if chosen:
            ax.errorbar(
                [row["center"] for row in chosen],
                [row["raw"] - view.shift for row in chosen],
                yerr=[row["own_half"] for row in chosen],
                capsize=3,
                zorder=5,
                **style,
            )
    ax.plot(view.grid, view.curve(view.grid) - view.shift, color=CURVE, lw=1.6, zorder=4, label=view.label)
    finish(
        ax,
        f"{title}\n{_state(view.shift)}; whiskers: own error of a bin, ±1.96·√q; lower means more errors",
        view.xlabel,
        "logit of a success minus the shift of the axis",
        out,
        view.log_x,
    )


def _draw_slices(view: SliceView, title: str, out: Path) -> None:
    """Draw the cells of a grid by its slices, minus the shift of the grid, with the curve of every determined slice."""
    numbers = sorted(view.cells)
    colors = plt.get_cmap("viridis")(np.linspace(0.0, 0.9, len(numbers)))
    fig, ax = plt.subplots(figsize=(11, 7), dpi=150)
    for color, key in zip(colors, numbers, strict=True):
        points = view.cells[key]
        determined = key in view.curves
        ax.errorbar(
            [x for x, _, _ in points],
            [value for _, value, _ in points],
            yerr=[half for _, _, half in points],
            fmt="o-" if view.joined else "o",
            color=color,
            mfc=color if determined else "white",
            ms=4,
            lw=1.1,
            capsize=2,
            label=view.names[key] + ("" if determined else " (level not determined)"),
        )
        if determined:
            grid = view.grids[key]
            ax.plot(grid, view.curves[key](grid), "--", color=color, lw=1.5)
    ax.plot([], [], "--", color="black", label=view.label)
    finish(
        ax,
        f"{title}\n{view.title}, {_state(view.shift)}; whiskers ±1.96·SE",
        view.xlabel,
        "logit of a success minus the shift of the grid; lower means more errors",
        out,
    )


def _draw_plateau(view: PlateauView, title: str, out: Path) -> None:
    """Draw the levels of the slices minus the shift and the law of the levels; a slice without a level is an open triangle."""
    fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
    if view.load:
        ax.errorbar(
            view.load,
            view.levels,
            yerr=view.halves,
            fmt="o-",
            color="black",
            ms=5,
            lw=0.9,
            capsize=3,
            label="level of a slice ± 1.96·SE",
        )
    ax.plot(view.grid, view.curve(view.grid), color=CURVE, lw=1.6, label=view.label)
    if view.lost:
        edge = blended_transform_factory(ax.transData, ax.transAxes)
        ax.plot(
            view.lost,
            [0.96] * len(view.lost),
            "^",
            transform=edge,
            color="black",
            mfc="white",
            ms=9,
            clip_on=False,
            label="slice whose level is not determined",
        )
    if view.note:
        ax.text(0.02, 0.03, view.note, transform=ax.transAxes, fontsize=8)
    finish(
        ax,
        f"{title}\n{view.title}, {_state(view.shift)}",
        view.xlabel,
        "level of a slice minus the shift, logit of a success",
        out,
    )


def _corrected_name(stem: str) -> list[str]:
    """Return the name of a figure after the shift correction."""
    return [f"{stem}-after-correction"]


@dataclass(frozen=True, slots=True)
class AxisChart:
    """The bins of an axis and its law, after the shift correction."""

    def names(self, entry: FigureEntry, section: Mapping[str, Any]) -> list[str]:
        """Return ``<stem>-after-correction``."""
        return _corrected_name(entry.stem)

    def draw(
        self,
        entry: FigureEntry,
        quantity: str,
        section: Mapping[str, Any],
        assignment: LawAssignment,
        head: str,
        folder: Path,
    ) -> list[Path]:
        """Draw the axis of the block of the entry with its law by the form of the block."""
        build = known_view(AXIS_VIEWS, quantity, entry.block)
        view = build(section, assignment.forms_of(quantity, entry.block))
        path = folder / f"{self.names(entry, section)[0]}.png"
        _draw_axis(view, f"{head}: {TITLES[quantity]}: {view.name}", path)
        return [path]


@dataclass(frozen=True, slots=True)
class SlicesChart:
    """The cells of a grid by its slices and the curve of every determined slice, after the shift correction."""

    def names(self, entry: FigureEntry, section: Mapping[str, Any]) -> list[str]:
        """Return ``<stem>-after-correction``."""
        return _corrected_name(entry.stem)

    def draw(
        self,
        entry: FigureEntry,
        quantity: str,
        section: Mapping[str, Any],
        assignment: LawAssignment,
        head: str,
        folder: Path,
    ) -> list[Path]:
        """Draw the slices of the grid with the law of a slice by the form of the block."""
        build = known_view(SLICE_VIEWS, quantity, entry.block)
        view = build(section, assignment.forms_of(quantity, entry.block))
        path = folder / f"{self.names(entry, section)[0]}.png"
        _draw_slices(view, f"{head}: {TITLES[quantity]}", path)
        return [path]


@dataclass(frozen=True, slots=True)
class PlateauChart:
    """The levels of the slices of a grid and the law of the level, after the shift correction."""

    def names(self, entry: FigureEntry, section: Mapping[str, Any]) -> list[str]:
        """Return ``<stem>-after-correction``."""
        return _corrected_name(entry.stem)

    def draw(
        self,
        entry: FigureEntry,
        quantity: str,
        section: Mapping[str, Any],
        assignment: LawAssignment,
        head: str,
        folder: Path,
    ) -> list[Path]:
        """Draw the levels of the slices with the law of the level by the form of the block."""
        build = known_view(PLATEAU_VIEWS, quantity, entry.block)
        view = build(section, assignment.forms_of(quantity, entry.block))
        path = folder / f"{self.names(entry, section)[0]}.png"
        _draw_plateau(view, f"{head}: {TITLES[quantity]}", path)
        return [path]


@dataclass(frozen=True, slots=True)
class SpreadChart:
    """The variance of the request shift by the groups of the three axes and its approximations."""

    def names(self, entry: FigureEntry, section: Mapping[str, Any]) -> list[str]:
        """Return ``<stem>-V``, ``<stem>-P`` and ``<stem>-M``; a quantity with one variance has none."""
        if not section["fit"].get("spread"):
            return []
        return [f"{entry.stem}-{letter}" for letter, _, _ in SPREAD_FIGURE_AXES]

    def draw(
        self,
        entry: FigureEntry,
        quantity: str,
        section: Mapping[str, Any],
        assignment: LawAssignment,
        head: str,
        folder: Path,
    ) -> list[Path]:
        """Draw the variance by the groups of every axis with its approximation, if there is one."""
        spread = section["fit"].get("spread")
        if not spread:
            return []
        paths = []
        for letter, name, xlabel in SPREAD_FIGURE_AXES:
            rows = sorted(spread[letter], key=lambda row: float(row["center"]))
            fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
            ax.errorbar(
                [float(row["center"]) for row in rows],
                [float(row["sigma2"]) for row in rows],
                yerr=[float(row["half"]) for row in rows],
                fmt="o-",
                color="black",
                ms=5,
                lw=0.9,
                capsize=3,
                label="group of bins",
            )
            law = section.get("spread_laws", {}).get(letter)
            if law is not None:
                drawing = spread_drawing(law)
                centers = np.array([float(row["center"]) for row in rows])
                grid = np.geomspace(centers.min(), centers.max(), 300)
                label = (
                    f"{drawing.formula(SPREAD_SYMBOLS[letter])}, χ² = {float(law['chi2']):.1f} "
                    f"over {law['n_points']} groups"
                )
                ax.plot(grid, drawing.curve(law, grid), color=CURVE, lw=1.6, label=label)
            path = folder / f"{entry.stem}-{letter}.png"
            finish(
                ax,
                f"{head}: variance of the request shift by {name}\nthe other two axes averaged over the "
                "requests; whiskers ±1.96·SE",
                xlabel,
                "variance of the request shift σ²",
                path,
            )
            paths.append(path)
        return paths


#: The kinds of figures by their names in the plan.
CHART_KINDS: Mapping[str, ChartKind] = {
    "axis": AxisChart(),
    "slices": SlicesChart(),
    "plateau": PlateauChart(),
    "spread": SpreadChart(),
}
