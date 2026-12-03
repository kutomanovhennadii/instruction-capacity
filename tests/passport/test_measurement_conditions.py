"""The conditions of a measurement: the points by their end, the tokens, the cost, the days of the purchase."""

from __future__ import annotations

from dataclasses import replace

import pytest

from iec.contracts import (
    GenParams,
    MeasurementDescription,
    ModelConfig,
    PointConditions,
    PointRecord,
    PointStatus,
    PurchasePeriod,
    Tariff,
)
from iec.passport.measurement_conditions import measurement_conditions

_DESCRIPTION = MeasurementDescription(
    model=ModelConfig("m", "mock", GenParams(max_tokens=200, seed=7), tokenizer_name="mock", context_window_tokens=1000),
    protocol_version="0.2",
    vocab_id="v_test",
    vocab_hash="sha256:abc",
    tariff=Tariff(input_usd_per_million=0.15, output_usd_per_million=0.6),
    purchased=PurchasePeriod("2026-09-29", "2026-11-05"),
)
_ANSWERED = PointRecord(
    conditions=PointConditions(D=2, n=1, m=1, seed_rules=1, seed_text=2, seed_order=0),
    rules=(("lake", "stone"),),
    source_text="lake tree",
    answer="stone tree",
    status=PointStatus.OK,
    prompt_tokens=1_000_000,
    response_tokens=2_000_000,
)
_EMPTY = replace(_ANSWERED, answer="", prompt_tokens=None, response_tokens=None)
_REFUSED = replace(_ANSWERED, answer=None, status=PointStatus.API_ERROR, prompt_tokens=None, response_tokens=None)
_UNSENT = replace(_REFUSED, status=PointStatus.NA)
_RECORDS = [_ANSWERED, _ANSWERED, _EMPTY, _REFUSED, _UNSENT]


def test_the_points_are_counted_by_their_end() -> None:
    points = measurement_conditions(_DESCRIPTION, _RECORDS)["points"]
    assert points == {"all": 5, "answered": 2, "empty_answers": 1, "failed_calls": 1, "not_sent": 1}


def test_the_tokens_are_summed_and_the_answered_points_without_a_counter_are_named() -> None:
    tokens = measurement_conditions(_DESCRIPTION, _RECORDS)["tokens"]
    # A refused call has no counter either, but it is named among the failed calls.
    assert tokens == {"prompts": 2_000_000, "answers": 4_000_000, "points_without_counter": 1}


def test_the_cost_goes_by_the_tariff() -> None:
    conditions = measurement_conditions(_DESCRIPTION, _RECORDS)
    assert conditions["cost_usd"] == pytest.approx(2 * 0.15 + 4 * 0.6)
    without = measurement_conditions(replace(_DESCRIPTION, tariff=None), _RECORDS)
    assert (without["tariff"], without["cost_usd"]) == (None, None)


def test_the_facts_of_the_description_are_kept() -> None:
    conditions = measurement_conditions(_DESCRIPTION, _RECORDS)
    assert conditions["purchased"] == {"first": "2026-09-29", "last": "2026-11-05"}
    assert conditions["generation"]["seed"] == 7
    assert (conditions["provider"], conditions["protocol_version"], conditions["vocab_id"]) == ("mock", "0.2", "v_test")
    assert measurement_conditions(replace(_DESCRIPTION, purchased=None), _RECORDS)["purchased"] is None
