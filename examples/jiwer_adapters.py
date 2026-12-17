"""Two ways of calling JiWER. Run: asr-scorecheck run examples.jiwer_adapters:correct"""
import jiwer

from asr_scorecheck import Protocol
from asr_scorecheck.reference import normalise

P = Protocol()


def correct(references, hypotheses):
    return jiwer.wer(
        [normalise(r, P) for r in references], [normalise(h, P) for h in hypotheses]
    )


def averaged_per_utterance(references, hypotheses):
    """A plausible mistake: the library is right, the code around it is not."""
    rates = [correct([r], [h]) for r, h in zip(references, hypotheses)]
    return sum(rates) / len(rates)
