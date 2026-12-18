import pytest

from asr_scorecheck import Protocol, check, reference
from asr_scorecheck.cases import CASES
from asr_scorecheck.check import applicable_faults, selftest

# Worked out by hand, independently of the reference scorer (default protocol).
HAND = {
    "identical": 0 / 4,
    "unequal_lengths": 1 / 9,
    "case_and_punctuation": 0 / 3,
    "reduplication": 2 / 4,
    "reduplication_joined": 1 / 2,
    "vowel_signs": 1 / 1,
    "empty_hypothesis": 3 / 5,
    "insertions": 3 / 2,
    "total_miss": 2 / 4,
    "word_boundary": 2 / 4,
}


@pytest.mark.parametrize("name", CASES)
def test_reference_matches_hand_values(name):
    assert reference.score(*CASES[name]) == pytest.approx(HAND[name])


@pytest.mark.parametrize(
    "protocol",
    [Protocol(), Protocol(metric="cer"), Protocol(aggregation="mean"), Protocol(hyphen="space"), Protocol(hyphen="join")],
)
def test_every_applicable_fault_is_detected(protocol):
    detected = selftest(protocol)
    assert [f for f in applicable_faults(protocol) if not detected[f]] == []


def test_crashing_scorer_is_reported():
    assert not any(r.passed for r in check(lambda r, h: 1 / 0))


def test_unknown_protocol_value_is_rejected():
    with pytest.raises(ValueError):
        Protocol(metric="bleu")


def test_jiwer_adapters():
    pytest.importorskip("jiwer")
    from examples.jiwer_adapters import averaged_per_utterance, correct

    assert all(r.passed for r in check(correct))
    assert not all(r.passed for r in check(averaged_per_utterance))


def test_naive_regex_example_is_caught():
    pytest.importorskip("jiwer")
    from examples.naive_regex import score

    failed = {r.case for r in check(score) if not r.passed}
    assert {"vowel_signs", "reduplication_joined"} <= failed
