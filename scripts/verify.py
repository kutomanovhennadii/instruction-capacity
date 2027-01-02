"""Verify a published measurement: files, vocabulary, tasks of the points and the passport.

Usage (from the repository of the public part, with the package installed):

    python scripts/verify.py artefacts/<measurement>
    python scripts/verify.py artefacts/<measurement> --vocab-dir assets/vocab --laws config/passport_laws.yaml --workers 8

Four checks: the SHA-256 of the files listed in ``measurement.json``; the vocabulary against
its reference version; the rule list and the source text of every point rebuilt from its
seeds; the passport recomputed from the points against ``passport_data.json`` (the composition
exactly, the numbers within the tolerance of computation), with the forms of the laws from
``--laws``, in a pool of ``--workers`` processes (by default one per processor; 1 - without a
pool). Exit code: 0 - all four passed; 1 - a check failed or an error occurred.
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from collections.abc import Sequence
from pathlib import Path

# OpenBLAS reads the number of its threads when numpy loads, so it is set before the first import of the package.
# One thread gives the same numbers on every run; a number set from outside is kept.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

from iec.infrastructure.exceptions import IECError  # noqa: E402
from iec.passport.laws.forms.law_assignment import build_law_assignment, load_law_assignment_config  # noqa: E402
from iec.passport.passport_data import calculation_pool  # noqa: E402
from iec.passport.verify import VerificationReport, verify_measurement  # noqa: E402

DEFAULT_VOCAB_DIR = Path(__file__).resolve().parents[1] / "assets" / "vocab"
DEFAULT_LAWS = Path(__file__).resolve().parents[1] / "config" / "passport_laws.yaml"
DEFAULT_WORKERS = os.cpu_count() or 1


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse the command line."""
    parser = argparse.ArgumentParser(description="Verify a published measurement.")
    parser.add_argument("measurement_dir", type=Path, help="published measurement directory")
    parser.add_argument(
        "--vocab-dir",
        type=Path,
        default=DEFAULT_VOCAB_DIR,
        help=f"folder of vocabularies and their references (default {DEFAULT_VOCAB_DIR})",
    )
    parser.add_argument(
        "--laws",
        type=Path,
        default=DEFAULT_LAWS,
        help=f"the assignment of the forms of the laws (default {DEFAULT_LAWS})",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"worker processes of the recomputation, 1 - without a pool (default {DEFAULT_WORKERS})",
    )
    return parser.parse_args(argv)


def print_report(report: VerificationReport) -> None:
    """Print every check with its differences and the result."""
    for check in report.checks:
        print(f"{check.name}: {'PASSED' if check.passed else 'FAILED'}")
        for line in check.details:
            print(f"  - {line}")
    print()
    print("RESULT: PASSED" if report.passed else "RESULT: FAILED")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command; return 0 when every check passed."""
    args = parse_args(argv)
    # The validator writes one INFO line per point; the report below says what matters.
    logging.disable(logging.INFO)
    try:
        assignment = build_law_assignment(load_law_assignment_config(args.laws.resolve()))
        with calculation_pool(args.workers) as executor:
            report = verify_measurement(
                args.measurement_dir.resolve(), args.vocab_dir.resolve(), assignment, executor=executor
            )
    except IECError as error:
        print(f"verification failed [{error.error_code}]: {error.message}", file=sys.stderr)
        return 1
    finally:
        logging.disable(logging.NOTSET)
    print_report(report)
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
