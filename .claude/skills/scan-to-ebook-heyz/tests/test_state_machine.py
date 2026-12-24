import pytest
from scripts.state_machine import assert_transition, can_transition


def test_happy_path_transitions():
    path = ["INGESTED","NORMALIZED","READ","TRANSCRIBED","RECONSTRUCTED","QA_PASS","MERGED","MASTER_VERIFIED"]
    assert all(can_transition(a, b) for a, b in zip(path, path[1:]))


def test_cannot_merge_before_qa():
    assert not can_transition("RECONSTRUCTED", "MERGED")
    with pytest.raises(ValueError):
        assert_transition("RECONSTRUCTED", "MERGED")


def test_review_cannot_bypass_qa_pass():
    assert not can_transition("REVIEW", "MERGED")
    assert not can_transition("REVIEW", "MASTER_VERIFIED")
    assert can_transition("REVIEW", "QA_PASS")
    assert can_transition("REVIEW", "RECONSTRUCTED")
    with pytest.raises(ValueError):
        assert_transition("REVIEW", "MERGED")


def test_missing_resolves_only_to_ingested():
    assert can_transition("MISSING", "INGESTED")
    assert not can_transition("MISSING", "QA_PASS")
