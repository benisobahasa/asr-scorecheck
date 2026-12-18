"""A common-looking normaliser. Run: asr-scorecheck run examples.naive_regex:score"""
import re

import jiwer


def _clean(text):
    # Looks like "remove punctuation". In Python, \w excludes many vowel signs,
    # so this also deletes them (Hindi, Tamil, ...) and joins hyphenated words.
    return re.sub(r"[^\w\s]", "", text.lower()).strip()


def score(references, hypotheses):
    return jiwer.wer([_clean(r) for r in references], [_clean(h) for h in hypotheses])
