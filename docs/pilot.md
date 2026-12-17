# Pilot findings (exploratory, December 2026)

We read the scoring code of 12 small public ASR repositories found through GitHub repository search. This is a convenience sample, **not** a prevalence estimate.

| Observation | Repositories |
|---|---|
| Report an unweighted mean of per-utterance WER (at least one labels it "Mean WER") | 3 of 12 |
| Normalise with the regex `[^\w\s]`, which in Python also deletes many vowel signs | 2 of 12 |
| No file matching `test_*.py` or `*_test.py` | 8 of 12 |

The first two rows overlap: 3 distinct repositories show at least one of them. We did not rerun their experiments, so we do not know how much any reported number changes, or whether every affected path was used for published results.

Reproduce the regex behaviour:

```python
import re
re.sub(r"[^\w\s]", "", "किताब")      # 'कतब'
re.sub(r"[^\w\s]", "", "anak-anak")  # 'anakanak'
```

Repositories are not named here because their authors have not yet been contacted.
