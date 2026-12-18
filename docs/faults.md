# Catalogue of checked mistakes

Each entry says what the mistake is, which cases detect it, and why it matters. Names match `asr-scorecheck selftest`.

| Fault | Detected by | Why it matters |
|---|---|---|
| `mean_aggregation` | `unequal_lengths`, `empty_hypothesis`, `total_miss` | A short utterance with one error weighs as much as a long perfect one. Example: utterances of 1 and 9 words with one error in the first give 10% at corpus level but 50% as a mean. |
| `normalise_reference_only` | `case_and_punctuation` | Surface differences count as errors, inflating WER. |
| `hyphen_mishandled` | `reduplication_joined` | Indonesian reduplication (`anak-anak`) is one written word with a hyphen; joining or splitting it changes word counts. |
| `drop_empty_hypothesis` | `empty_hypothesis` | Complete failures vanish from the average, which flatters the system. |
| `swapped_arguments` | five cases | The denominator becomes the hypothesis length, so the reported rate no longer measures errors per reference word. |
| `drop_high_error` | five cases | Removing the worst utterances makes results incomparable with studies that keep them. |
| `strip_combining_marks` | `vowel_signs` | Deleting vowel signs merges distinct words in Indic scripts. See [Manohar et al., EMNLP 2024](https://arxiv.org/abs/2409.02449) on normalisation in multilingual ASR evaluation. |
| `cer_space_mishandled` | CER cases | Counting spaces or not changes the character denominator. |

## Adding a case or a fault

A case is a pair of lists in `src/asr_scorecheck/cases.py` plus a **hand-worked** expected value in `tests/test_scorecheck.py`. A fault is a switch in `reference.py`; `selftest` must show at least one case that detects it.
