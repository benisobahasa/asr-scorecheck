# asr-scorecheck

**Does your ASR evaluation code compute the number you think it does?**

`asr-scorecheck` checks the code *around* your WER/CER library (normalisation, aggregation, filtering, argument order) against the protocol you declare. It uses small, hand-verifiable Indonesian, Hindi and English cases.

Status: early prototype (v0.1). No audio, model or GPU needed.

## Quickstart

```bash
git clone https://github.com/benisobahasa/asr-scorecheck
cd asr-scorecheck
pip install -e ".[dev]"
asr-scorecheck selftest
asr-scorecheck run examples.jiwer_adapters:averaged_per_utterance   # fails on purpose
```

Check your own code with a function that returns a fraction:

```python
# my_adapter.py
def score(references: list[str], hypotheses: list[str]) -> float:
    ...  # call your own normalisation and scoring here
```

```bash
asr-scorecheck run my_adapter:score --protocol examples/protocol.json
```

## Declaring a protocol

| Key | Values | Default |
|---|---|---|
| `metric` | `wer`, `cer` | `wer` |
| `aggregation` | `corpus`, `mean` | `corpus` |
| `lowercase` | `true`, `false` | `true` |
| `strip_punctuation` | `true`, `false` | `true` |
| `hyphen` | `keep`, `space`, `join` | `keep` |
| `cer_spaces` | `count`, `ignore` | `count` |

Text is always NFC-normalised. A failing case means "differs from the declared protocol", not "the research is wrong".

## How the checks are checked

The reference scorer can switch on one known mistake at a time. `selftest` confirms that at least one case detects each applicable mistake. These faults are hand-written; automated source-level mutation is future work.

## Documentation

- [Pilot findings](docs/pilot.md)
- [Related work and what is different here](docs/related-work.md)
- [Planned audit protocol](docs/audit-protocol.md)

## Limits

It does not check data splits, audio processing, number verbalisation, multi-reference or multi-speaker scoring.

## License

MIT
