"""The capacities in the passport: the main ones that a user reads first, and those of a quantity for a specialist.

The main capacities stand right after the conditions of the passport: one table with the instruction capacity and the fatigue
capacity of the three quantities by the laws, each with its error, and a star at a number that continues its law beyond the
measured loads. The capacities of a quantity stand in its section after the level, where the laws that give them are: by the law
with the 95% interval and next to it by the bins, with what they are. The zero point and the level 0.5 at which the capacities are
taken stand in the part of the formula. Nothing is computed here: every number comes from the passport dictionary.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from iec.passport.document.bin_tables import table
from iec.passport.document.number_text import size, with_error
from iec.passport.document.text_cells import PAST_FLOAT, PAST_SEARCH, capacity_rows

#: The rows of the main table in the order of the document: the section and what it measures.
MAIN_ROWS = (
    ("P_sync", "Synchronization: a word stands on its place"),
    ("H", "Replacements: a rule word is replaced correctly"),
    ("F", "Background: no false replacements"),
)
#: The columns of the main table: the key of a capacity and its head.
MAIN_COLUMNS = (
    ("instruction_capacity", "Instruction capacity, rules"),
    ("fatigue_capacity_words", "Fatigue capacity, words"),
)
#: A capacity that the laws do not give.
NOT_DETERMINED = "not determined"
#: The mark of a number that continues its law beyond the measured loads.
CONTINUATION_MARK = r"\*"
#: The note to the mark: how the number is obtained. The single thread is set by the commands that build and verify a passport.
CONTINUATION_NOTE = (
    "The number is obtained by extrapolation of the law. The matrix computations are performed with the BLAS library "
    "in a single thread."
)
#: What the capacities of a quantity are, in its section.
MEANINGS: Mapping[str, str] = {
    "P_sync": (
        "The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the "
        "slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along "
        "those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than "
        "10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one "
        "rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$."
    ),
    "H": (
        "The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule "
        "numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, "
        "on a text of the same length."
    ),
    "F": (
        "The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a "
        "text of the same length at the zero point."
    ),
}


def main_cell(row: Mapping[str, Any]) -> str:
    """Write a capacity of the main table: its value with the error and the star of a continuation of the law.

    Args:
        row: The row of the capacity by the law.
    """
    if row["status"] == "beyond_range":
        return PAST_SEARCH
    if "interval" not in row:
        return NOT_DETERMINED
    if row["value"] is None:
        return PAST_FLOAT
    mark = f" {CONTINUATION_MARK}" if row["status"] == "extrapolated" else ""
    if row["plus_minus"] is None:
        return f"{size(float(row['value']))} ± {PAST_FLOAT}{mark}"
    return f"{with_error(float(row['value']), float(row['plus_minus']))}{mark}"


def _by_law(section: Mapping[str, Any], key: str) -> Mapping[str, Any] | None:
    """Return the row of a capacity by the law; ``None`` - the quantity has no laws."""
    rows = section.get("capacities", ())
    return next((row for row in rows if row["method"] == "law" and row["key"] == key), None)


def main_capacities_lines(passport: Mapping[str, Any]) -> list[str]:
    """Return the part of the main capacities: one table and the notes to it.

    Args:
        passport: The passport dictionary with the sections ``P_sync``, ``H`` and ``F``.
    """
    body: list[list[str]] = []
    continued = wide = False
    for quantity, name in MAIN_ROWS:
        cells = [name]
        for key, _ in MAIN_COLUMNS:
            row = _by_law(passport[quantity], key)
            cells.append(NOT_DETERMINED if row is None else main_cell(row))
            if row is not None and row.get("value") is not None:
                continued = continued or row["status"] == "extrapolated"
                error = row.get("plus_minus")
                wide = wide or error is None or float(error) > float(row["value"])
        body.append(cells)
    lines = [
        "## The main capacities",
        "",
        "The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. "
        "The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.",
        "",
        *table(("", *(head for _, head in MAIN_COLUMNS)), body),
    ]
    notes: list[str] = []
    if continued:
        notes.append(f"{CONTINUATION_MARK} {CONTINUATION_NOTE}")
    if wide:
        notes.append(
            "An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the "
            "section of the quantity."
        )
    return [*lines, " ".join(notes), ""] if notes else lines


def zero_point_lines() -> list[str]:
    """Return the zero point and the level of the capacities, common to the three quantities."""
    return [
        "### The zero point and the level of the capacities",
        "",
        "The zero point of a capacity is a text of 20 words, the start of the answer, the density at the maximum of its law (for "
        r"$P_{\mathrm{sync}}$, the vanishing density) and one rule; every other axis of the capacity is set by its definition.",
        "",
        "The capacities are taken at the level 0.5. At it the share of successes over all requests and the success of the median "
        "request reach one half at the same logit, zero, whatever the variance of the request shift: a capacity is the load at which "
        "the laws bring the logit of the median request to zero, and it does not depend on that variance.",
        "",
    ]


def capacities_lines(quantity: str, section: Mapping[str, Any]) -> list[str]:
    """Return the part of the capacities of a quantity in its section.

    Args:
        quantity: ``P_sync``, ``H`` or ``F``.
        section: The section of the quantity, with laws.
    """
    return [
        "### The capacities",
        "",
        *capacity_rows(section["capacities"]),
        "",
        MEANINGS[quantity],
        "",
    ]
