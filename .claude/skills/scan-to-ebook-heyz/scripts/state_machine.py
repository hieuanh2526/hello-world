#!/usr/bin/env python3
"""Executable production state machine for scan-to-ebook-heyz v2.0.0."""

NORMAL = [
    "INGESTED", "NORMALIZED", "READ", "TRANSCRIBED",
    "RECONSTRUCTED", "QA_PASS", "MERGED", "MASTER_VERIFIED",
]
EXCEPTIONS = ["REVIEW", "BLOCKED", "MISSING", "CONFLICT"]
ALL_STATES = NORMAL + EXCEPTIONS

_TRANSITIONS = {
    "INGESTED": {"NORMALIZED", "REVIEW", "BLOCKED", "CONFLICT"},
    "NORMALIZED": {"READ", "REVIEW", "BLOCKED", "CONFLICT"},
    "READ": {"TRANSCRIBED", "REVIEW", "BLOCKED", "CONFLICT"},
    "TRANSCRIBED": {"RECONSTRUCTED", "REVIEW", "BLOCKED", "CONFLICT"},
    "RECONSTRUCTED": {"QA_PASS", "REVIEW", "BLOCKED", "CONFLICT"},
    "QA_PASS": {"MERGED", "REVIEW", "BLOCKED", "CONFLICT"},
    "MERGED": {"MASTER_VERIFIED", "REVIEW", "BLOCKED", "CONFLICT"},
    "MASTER_VERIFIED": {"REVIEW", "BLOCKED", "CONFLICT"},
    "MISSING": {"INGESTED"},
    # Guard fix (v2.0.0): REVIEW can never bypass QA_PASS to enter MERGED or MASTER_VERIFIED.
    "REVIEW": set(NORMAL) - {"MERGED", "MASTER_VERIFIED"} | {"BLOCKED", "CONFLICT"},
    "BLOCKED": {"REVIEW", "INGESTED", "NORMALIZED", "READ", "TRANSCRIBED", "RECONSTRUCTED"},
    "CONFLICT": {"REVIEW", "INGESTED", "NORMALIZED", "READ", "TRANSCRIBED"},
}


def can_transition(current: str, target: str) -> bool:
    if current not in ALL_STATES or target not in ALL_STATES:
        return False
    return target in _TRANSITIONS.get(current, set())


def assert_transition(current: str, target: str) -> None:
    if not can_transition(current, target):
        raise ValueError(f"Illegal state transition: {current} -> {target}")
