"""Small, dependency-free reference scorer.

`faults` switches on one known mistake. It is used only to check that the
test cases can actually detect that mistake (seeded-fault validation).
"""
import unicodedata

from .protocol import Protocol

FAULTS = {
    "mean_aggregation": "Averages per-utterance rates when corpus-level is declared (or the reverse).",
    "normalise_reference_only": "Normalises the reference but not the hypothesis.",
    "hyphen_mishandled": "Treats hyphens differently from the declared rule.",
    "drop_empty_hypothesis": "Silently skips utterances with an empty hypothesis.",
    "swapped_arguments": "Passes hypothesis as reference and reference as hypothesis.",
    "drop_high_error": "Excludes utterances whose error rate is 1.0 or higher.",
    "strip_combining_marks": "Deletes vowel signs and other combining marks as if they were punctuation.",
    "cer_space_mishandled": "Counts spaces in CER differently from the declared rule.",
}


def normalise(text, p, hyphen=None):
    text = unicodedata.normalize("NFC", text)
    if p.lowercase:
        text = text.lower()
    hyphen = hyphen or p.hyphen
    if hyphen != "keep":
        text = text.replace("-", " " if hyphen == "space" else "")
    if p.strip_punctuation:
        text = "".join(
            c for c in text if c == "-" or not unicodedata.category(c).startswith("P")
        )
    return " ".join(text.split())


def strip_marks(text):
    return "".join(c for c in text if not unicodedata.category(c).startswith("M"))


def tokens(text, p, spaces):
    if p.metric == "wer":
        return text.split()
    return list(text if spaces == "count" else text.replace(" ", ""))


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        diag, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            diag, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, diag + (x != y))
    return row[-1]


def score(references, hypotheses, protocol=Protocol(), fault=None):
    if len(references) != len(hypotheses):
        raise ValueError("references and hypotheses differ in length")
    if fault is not None and fault not in FAULTS:
        raise ValueError(f"unknown fault: {fault}")
    p = protocol
    hyphen, spaces, aggregation = p.hyphen, p.cer_spaces, p.aggregation
    if fault == "hyphen_mishandled":
        hyphen = "join" if p.hyphen != "join" else "space"
    if fault == "cer_space_mishandled":
        spaces = "ignore" if spaces == "count" else "count"
    if fault == "mean_aggregation":
        aggregation = "mean" if aggregation == "corpus" else "corpus"

    pairs = []
    for ref, hyp in zip(references, hypotheses):
        if fault == "drop_empty_hypothesis" and not hyp.strip():
            continue
        ref_n = normalise(ref, p, hyphen)
        hyp_n = hyp if fault == "normalise_reference_only" else normalise(hyp, p, hyphen)
        if fault == "strip_combining_marks":
            ref_n, hyp_n = strip_marks(ref_n), strip_marks(hyp_n)
        if fault == "swapped_arguments":
            ref_n, hyp_n = hyp_n, ref_n
        r, h = tokens(ref_n, p, spaces), tokens(hyp_n, p, spaces)
        errors, length = edit_distance(r, h), len(r)
        if fault == "drop_high_error" and errors >= length:
            continue
        pairs.append((errors, length))

    if aggregation == "mean":
        rates = [e / n for e, n in pairs if n]
        return sum(rates) / len(rates) if rates else 0.0
    total = sum(n for _, n in pairs)
    return sum(e for e, _ in pairs) / total if total else 0.0
