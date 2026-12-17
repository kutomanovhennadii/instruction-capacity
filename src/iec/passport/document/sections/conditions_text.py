"""The conditions under which a passport was made: the first part of the document.

The part says what a reader must know before the numbers: the model and its generation, when the points were purchased and when
the passport was built, how many points, trials and tokens it took and what they cost, the protocol and the vocabulary, the
licences. Nothing is computed here: the facts come from ``conditions`` and ``built`` of the passport dictionary.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from iec.passport.document.bin_tables import table

#: The quantities whose trials are named, and their names.
TRIALS = (("P_sync", "synchronization"), ("H", "replacements"), ("F", "background"))
#: The ends of a point without an answer in the order of the text, and their names.
ENDS = (
    ("empty_answers", "with an empty answer"),
    ("failed_calls", "with a failed call"),
    ("not_sent", "past the limits of the model, not sent"),
)
#: The licences of the repository: ``LICENSE`` and ``LICENSE-CC-BY-4.0.txt``.
LICENSE = "the passport and the data: CC BY 4.0; the code: MIT"
#: The licence of a measurement through the OpenAI API: the terms of OpenAI do not let its answers train competing models.
OPENAI_LICENSE = (
    "the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, "
    "not to develop models that compete with OpenAI; the code: MIT"
)
#: How many characters of the hash of the vocabulary are printed; the whole hash stands in ``measurement.json``.
HASH_LENGTH = len("sha256:") + 16
NOT_RECORDED = "not recorded"


def _points(points: Mapping[str, Any]) -> str:
    """Write the number of the points and how the points without an answer ended."""
    parts = [f"{int(points['answered']):,} answered"]
    parts += [f"{int(points[key]):,} {name}" for key, name in ENDS if points[key]]
    return f"{int(points['all']):,}: {', '.join(parts)}"


def _tokens(tokens: Mapping[str, Any]) -> str:
    """Write the tokens of the prompts and of the answers and how many answered points have no counter."""
    text = f"{int(tokens['prompts']):,} of the prompts, {int(tokens['answers']):,} of the answers"
    without = int(tokens["points_without_counter"])
    return f"{text}; {without:,} points have no counter" if without else text


def _price(value: float) -> str:
    """Write a price of a million tokens: with cents, or whole when cents do not hold it."""
    return f"${value:.2f}" if round(value, 2) == value else f"${value:g}"


def _cost(conditions: Mapping[str, Any]) -> str:
    """Write the cost of the points at the tariff of the measurement."""
    tariff = conditions["tariff"]
    if tariff is None:
        return "the tariff is not recorded"
    prompts, answers = float(tariff["input_usd_per_million"]), float(tariff["output_usd_per_million"])
    return f"${float(conditions['cost_usd']):,.2f}, at {_price(prompts)} and {_price(answers)} per million tokens"


def _days(purchased: Mapping[str, Any] | None) -> str:
    """Write the days of the purchase of the points."""
    if purchased is None:
        return NOT_RECORDED
    first, last = purchased["first"], purchased["last"]
    return f"on {first}" if first == last else f"from {first} to {last}"


def _generation(generation: Mapping[str, Any]) -> str:
    """Write the parameters of the generation."""
    seed = generation["seed"]
    return (
        f"temperature {float(generation['temperature']):g}, top-p {float(generation['top_p']):g}, "
        f"{'no seed' if seed is None else f'seed {seed}'}, at most {int(generation['max_tokens']):,} tokens of an answer"
    )


def conditions_lines(passport: Mapping[str, Any]) -> list[str]:
    """Return the part of the conditions: one table and where the method is described.

    Args:
        passport: The passport dictionary with ``conditions`` and ``built``.
    """
    conditions, built = passport["conditions"], passport["built"]
    trials = ", ".join(f"{int(passport[key]['fit']['trials']):,} of {name}" for key, name in TRIALS)
    window = conditions["context_window_tokens"]
    rows = [
        ("Model", f"`{passport['model']['id']}`, provider {conditions['provider']}"),
        ("Points purchased", _days(conditions["purchased"])),
        ("Passport built", f"{built['day']} by IEC {built['version']}"),
        ("Points", _points(conditions["points"])),
        ("Tokens", _tokens(conditions["tokens"])),
        ("Cost", _cost(conditions)),
        ("Trials", trials),
        ("Generation", _generation(conditions["generation"])),
        ("Context window", NOT_RECORDED if window is None else f"{int(window):,} tokens"),
        ("Tokenizer", conditions["tokenizer"] or passport["model"]["id"]),
        ("Protocol", conditions["protocol_version"]),
        ("Vocabulary", f"`{conditions['vocab_id']}`, {conditions['vocab_hash'][:HASH_LENGTH]}…"),
        ("Measurement", f"`{passport['model']['experiment_id']}`"),
        ("License", OPENAI_LICENSE if conditions["provider"] == "openai" else LICENSE),
    ]
    return [
        "## How this passport was made",
        "",
        *table(("Condition", "Value"), rows),
        "The method is described in `docs/05-passport-model.md` of the repository.",
        "",
    ]
