"""The conditions under which a measurement was made: the facts of the first part of its passport.

The facts come from the description of the measurement - the model and its generation, the protocol, the vocabulary, the
tariff, the days of the purchase - and from its point records: how many points there are and how they ended, how many tokens
the provider counted and what they cost at the tariff. The tokens are summed over the points with a counter, and the answered
points without one are named: the sum does not hold their tokens. The passport publishes the facts under ``conditions``, so
``verify`` recomputes and compares them as everything else.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from typing import Any

from iec.contracts import MeasurementDescription, PointRecord, PointStatus, is_empty_answer


def measurement_conditions(
    description: MeasurementDescription, records: Sequence[PointRecord]
) -> dict[str, Any]:
    """Return the conditions of a measurement.

    Args:
        description: The description of the measurement.
        records: All its point records, the failed ones too.

    Returns:
        ``provider``, ``generation``, ``tokenizer``, ``context_window_tokens``, ``response_ceiling_tokens``,
        ``protocol_version``, ``vocab_id``, ``vocab_hash``, ``purchased`` (``first`` and ``last`` or ``None``), ``points``
        (how many and how they ended), ``tokens`` (of the prompts and of the answers, and the answered points without a
        counter), ``tariff`` and ``cost_usd`` (``None`` without a tariff).
    """
    statuses = Counter(record.status for record in records)
    empty = sum(is_empty_answer(record) for record in records)
    prompts = sum(record.prompt_tokens or 0 for record in records)
    answers = sum(record.response_tokens or 0 for record in records)
    uncounted = sum(
        record.status is PointStatus.OK
        and (record.prompt_tokens is None or record.response_tokens is None)
        for record in records
    )
    model, tariff, purchased = description.model, description.tariff, description.purchased
    return {
        "provider": model.provider,
        "generation": model.gen_params.as_dict(),
        "tokenizer": model.tokenizer_name,
        "context_window_tokens": model.context_window_tokens,
        "response_ceiling_tokens": model.response_ceiling_tokens,
        "protocol_version": description.protocol_version,
        "vocab_id": description.vocab_id,
        "vocab_hash": description.vocab_hash,
        "purchased": None if purchased is None else purchased.as_dict(),
        "points": {
            "all": len(records),
            "answered": statuses[PointStatus.OK] - empty,
            "empty_answers": empty,
            "failed_calls": statuses[PointStatus.API_ERROR],
            "not_sent": statuses[PointStatus.NA],
        },
        "tokens": {"prompts": prompts, "answers": answers, "points_without_counter": uncounted},
        "tariff": None if tariff is None else tariff.as_dict(),
        "cost_usd": None if tariff is None else tariff.cost_usd(prompts, answers),
    }
