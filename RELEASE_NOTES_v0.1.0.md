## asr-scorecheck v0.1.0: initial prototype

Conformance checks for ASR scoring code (WER/CER). Early prototype; the interface may change.

**Included**
- Declared-protocol reference scorer and ten hand-checkable cases (Indonesian, Hindi, English)
- `asr-scorecheck run` and `asr-scorecheck selftest`
- Seven hand-seeded faults, each detected by at least one case
- JiWER examples, including a normaliser that deletes vowel signs

**Install**
```
pip install git+https://github.com/benisobahasa/asr-scorecheck@v0.1.0
```

**Known limits**
- Scoring logic only (no data splits or audio)
- Faults are hand-written; automated mutation is future work
- Not on PyPI yet
