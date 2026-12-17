"""Run a scoring function against the cases for a declared protocol."""
import math
from dataclasses import dataclass

from . import reference
from .cases import CASES
from .protocol import Protocol


@dataclass(frozen=True)
class Result:
    case: str
    expected: float
    actual: object
    passed: bool


def check(scorer, protocol=Protocol(), tolerance=1e-6):
    """`scorer(references, hypotheses)` must return a fraction (0.25, not 25)."""
    results = []
    for name, (refs, hyps) in CASES.items():
        expected = reference.score(refs, hyps, protocol)
        try:
            actual = float(scorer(list(refs), list(hyps)))
            passed = math.isclose(actual, expected, abs_tol=tolerance)
        except Exception as exc:  # a crash is a finding, not a tool failure
            actual, passed = f"{type(exc).__name__}: {exc}", False
        results.append(Result(name, expected, actual, passed))
    return results


def selftest(protocol=Protocol()):
    """For each seeded fault, list the cases that detect it."""
    detected = {}
    for fault in reference.FAULTS:
        results = check(
            lambda r, h, f=fault: reference.score(r, h, protocol, fault=f), protocol
        )
        detected[fault] = [x.case for x in results if not x.passed]
    return detected


def applicable_faults(protocol):
    """A space-handling fault cannot change a WER, so it is not counted there."""
    skip = {"cer_space_mishandled"} if protocol.metric == "wer" else set()
    return [f for f in reference.FAULTS if f not in skip]
