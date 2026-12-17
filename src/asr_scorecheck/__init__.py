"""Conformance checks for ASR scoring code (WER / CER)."""
from .check import check
from .protocol import Protocol

__all__ = ["check", "Protocol"]
__version__ = "0.1.0"
