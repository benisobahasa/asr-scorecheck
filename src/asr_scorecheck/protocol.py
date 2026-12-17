"""The scoring protocol a study declares. Expected values follow from it."""
import json
from dataclasses import dataclass, fields

CHOICES = {
    "metric": ("wer", "cer"),
    "aggregation": ("corpus", "mean"),
    "hyphen": ("keep", "space", "join"),
    "cer_spaces": ("count", "ignore"),
}


@dataclass(frozen=True)
class Protocol:
    metric: str = "wer"
    aggregation: str = "corpus"
    lowercase: bool = True
    strip_punctuation: bool = True
    hyphen: str = "keep"
    cer_spaces: str = "count"

    def __post_init__(self):
        for name, allowed in CHOICES.items():
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name} must be one of {allowed}")
        for name in ("lowercase", "strip_punctuation"):
            if not isinstance(getattr(self, name), bool):
                raise ValueError(f"{name} must be true or false")

    @classmethod
    def load(cls, path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        unknown = set(data) - {f.name for f in fields(cls)}
        if unknown:
            raise ValueError(f"unknown protocol keys: {sorted(unknown)}")
        return cls(**data)
