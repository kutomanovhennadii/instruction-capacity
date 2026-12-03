"""The tables of the bins of the passport: the bounds of a bin, its requests, the value after the correction, the law.

Every axis and every grid of a quantity has its table; the tables carry the base values of the passport as the passports of
version 0.1 did. The document computes nothing: the value after the correction and the law after it come from the rows, the
shift of a row is its coefficient minus its value after the correction. A bin without a coefficient is named ``excluded``.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from iec.passport.document.number_text import number
from iec.passport.laws.law_rows import HALF


def bound(value: float) -> str:
    """Write a bound of a bin: a whole number as such, a density or a share by three significant digits."""
    if float(value) == int(value):
        return f"{int(value):,}"
    return f"{value:.3g}"


def table(head: Sequence[str], rows: Iterable[Sequence[str]]) -> list[str]:
    """Return the lines of a table."""
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return [*lines, ""]


def _value(row: Mapping[str, Any]) -> str:
    """Write the value of a bin after the correction with its half-width and the mark of its status."""
    if "restored" not in row:
        return "excluded"
    mark = {"reference": ", reference", "outlier": ", outside the law"}.get(str(row["status"]), "")
    return f"{number(float(row['restored']))} ± {number(float(row['restored_half']))}{mark}"


def _law(row: Mapping[str, Any]) -> str:
    """Write the law of a bin after the correction: the law minus the shift of the bin."""
    if "law" not in row or "restored" not in row:
        return "—"
    return number(float(row["law"]) - (float(row["raw"]) - float(row["restored"])))


def axis_table(title: str, rows: Iterable[Mapping[str, Any]], unit: str) -> list[str]:
    """Return the table of the bins of an axis: number, bounds, requests, value after the correction, law.

    Args:
        title: The heading of the table.
        rows: The rows of the axis.
        unit: The unit of the bounds as the head of a column, such as ``Density``.
    """
    body = [
        [
            str(row["bin"]),
            bound(float(row["lower"])),
            bound(float(row["upper"])),
            f"{int(row['points']):,}",
            _value(row),
            _law(row),
        ]
        for row in rows
    ]
    head = ["Bin", f"{unit} from", f"{unit} to", "Requests", "Value ± half-width", "Law"]
    return [f"#### {title}", "", *table(head, body)]


def grid_table(title: str, rows: Iterable[Mapping[str, Any]], key: str) -> list[str]:
    """Return the table of the cells of a grid of two axes.

    Args:
        title: The heading of the table.
        rows: The rows of the cells.
        key: The grid: ``V`` of the length and the word number, ``M`` of the rules and the density.
    """
    length = key == "V"
    heads = (
        ("Text from", "Text to", "Word from", "Word to")
        if length
        else ("Rules from", "Rules to", "Density from", "Density to")
    )
    body: list[list[str]] = []
    for row in rows:
        first, second = (row["words"], row["s_words"]) if length else (row["rules"], row["density"])
        label = f"V{row['v_bin']}·S{row['s_bin']}" if length else f"M{row['m_bin']}·P{row['p_bin']}"
        body.append(
            [
                label,
                bound(float(first[0])),
                bound(float(first[1])),
                bound(float(second[0])),
                bound(float(second[1])),
                f"{int(row['points']):,}",
                _value(row),
                _law(row),
            ]
        )
    head = ["Cell", *heads, "Requests", "Value ± half-width", "Law"]
    return [f"#### {title}", "", *table(head, body)]


def slice_table(
    title: str, rows: Iterable[Mapping[str, Any]], unit: str, bounds_key: str, shift: float
) -> list[str]:
    """Return the table of the slices of a grid: bounds, cells, level after the correction, the law of the levels.

    Args:
        title: The heading of the table.
        rows: The rows of the slices; a row of P_sync holds ``mu_v`` after the correction, a row of H in the coding of the fit.
        unit: The unit of the bounds.
        bounds_key: The key of the bounds in a row: ``words`` or ``rules``.
        shift: The shift subtracted from the level and from the law: zero for P_sync, ``mu_0`` for H.
    """
    body: list[list[str]] = []
    for position, row in enumerate(rows, start=1):
        low, high = row[bounds_key]
        start = [str(position), bound(float(low)), bound(float(high)), str(row["cells"])]
        if not row.get("determined"):
            body.append([*start, "—", "—", f"not determined: {row['reason']}"])
            continue
        half = HALF * float(row["se"]) if "se" in row else float(row["half"])
        body.append(
            [
                *start,
                f"{number(float(row['mu_v']) - shift)} ± {number(half)}",
                number(float(row["law"]) - shift),
                "",
            ]
        )
    head = ["Slice", f"{unit} from", f"{unit} to", "Cells", "Level ± half-width", "Law", "Note"]
    return [f"#### {title}", "", *table(head, body)]
