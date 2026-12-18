# asr-scorecheck

[![CI](https://github.com/benisobahasa/asr-scorecheck/actions/workflows/ci.yml/badge.svg)](https://github.com/benisobahasa/asr-scorecheck/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Status: early prototype](https://img.shields.io/badge/status-early%20prototype-orange)

**Does your ASR evaluation code compute the number you think it does?**

Libraries such as JiWER compute edit distances correctly. The risk sits in the code *around* them: text cleaning, averaging, filtering, argument order. That code can run without errors and still report a different quantity from the one described in your paper.

`asr-scorecheck` runs your scoring function against small, hand-checkable Indonesian, Hindi and English cases and compares the result with a protocol you declare. No audio, model or GPU is needed.

## A concrete example

This line looks like "remove punctuation":

```python
re.sub(r"[^\w\s]", "", text)
```

In Python it also deletes many vowel signs, and it glues hyphenated words together:

```python
>>> re.sub(r"[^\w\s]", "", "किताब")
'कतब'
>>> re.sub(r"[^\w\s]", "", "anak-anak")
'anakanak'
```

So a real recognition error (`किताब` heard as `कताब`) scores as a perfect match. The checker catches it:

```console
$ asr-scorecheck run examples.naive_regex:score
FAIL reduplication_joined: expected 0.5000, got 0.0000
FAIL vowel_signs: expected 1.0000, got 0.0000
...
```

## Install

Not on PyPI yet. Install from GitHub (Python 3.10+):

```bash
pip install git+https://github.com/benisobahasa/asr-scorecheck
# or, to run the examples and tests
git clone https://github.com/benisobahasa/asr-scorecheck && cd asr-scorecheck
pip install -e ".[dev]"
```

## Use it on your own code

Write a function that takes references and hypotheses and returns a **fraction** (0.25, not 25):

```python
# my_adapter.py
def score(references: list[str], hypotheses: list[str]) -> float:
    ...  # call your own normalisation and scoring here
```

```bash
asr-scorecheck run my_adapter:score --protocol protocol.json
```

Or from Python / pytest:

```python
from asr_scorecheck import Protocol, check

results = check(score, Protocol(aggregation="corpus"))
assert all(r.passed for r in results), [r for r in results if not r.passed]
```

A failing case means "differs from the declared protocol", not "the research is wrong". Several failures can share one cause.

## Declaring a protocol

| Key | Values | Default |
|---|---|---|
| `metric` | `wer`, `cer` | `wer` |
| `aggregation` | `corpus`, `mean` | `corpus` |
| `lowercase` | `true`, `false` | `true` |
| `strip_punctuation` | `true`, `false` | `true` |
| `hyphen` | `keep`, `space`, `join` | `keep` |
| `cer_spaces` | `count`, `ignore` | `count` |

Text is always NFC-normalised. See [`examples/protocol.json`](examples/protocol.json). If your study uses rules not listed here (number verbalisation, for example), this version cannot express them.

## What it catches

| Mistake | Example |
|---|---|
| Averaging per-utterance rates when corpus-level is declared | `np.mean` over per-sentence WER |
| Normalising only one side | Lowercasing the reference but not the hypothesis |
| Hyphen handling that differs from the declaration | `anak-anak` becoming `anakanak` |
| Silently dropping empty hypotheses | Skipping failed transcriptions |
| Swapped arguments | The denominator becomes the hypothesis length |
| Excluding utterances with error rate ≥ 1 | Trimming the worst cases |
| Deleting combining marks | The regex above |
| Space handling in CER | Counting spaces when the protocol ignores them |

Details and expected behaviour: [docs/faults.md](docs/faults.md).

## How the checks are checked

The reference scorer can switch on one known mistake at a time. `asr-scorecheck selftest` confirms that at least one case detects each applicable mistake:

```console
$ asr-scorecheck selftest
DETECTED mean_aggregation: unequal_lengths, empty_hypothesis, total_miss
DETECTED normalise_reference_only: case_and_punctuation
DETECTED hyphen_mishandled: reduplication_joined
DETECTED drop_empty_hypothesis: empty_hypothesis
DETECTED swapped_arguments: reduplication, empty_hypothesis, insertions, total_miss, word_boundary
DETECTED drop_high_error: unequal_lengths, vowel_signs, empty_hypothesis, insertions, total_miss
DETECTED strip_combining_marks: vowel_signs
7/7 seeded faults detected
```

These faults are written by hand. Automated source-level mutation is not implemented yet.

## Limits

- It checks scoring logic only: not data splits, audio processing, number verbalisation, or multi-reference and multi-speaker scoring.
- Ten cases is a small suite. Passing means "no mistake of these kinds found", not "correct".
- Cases cover Indonesian, Hindi and English; other scripts are untested.
- The checker needs a function that can be called on plain strings.

## Project status and documents

- [Pilot findings](docs/pilot.md): an exploratory reading of 12 small repositories, not a prevalence estimate
- [Related work](docs/related-work.md)
- [Planned audit protocol](docs/audit-protocol.md)
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## Citing

See [`CITATION.cff`](CITATION.cff).

## License

MIT
