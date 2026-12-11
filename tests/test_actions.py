import pytest
from lerobot_bridge.actions import normalize_action


def test_normalize_action_clips():
    assert normalize_action([2, -2, 0, 0, 0, 0]).tolist() == [1, -1, 0, 0, 0, 0]


def test_normalize_action_checks_size():
    with pytest.raises(ValueError):
        normalize_action([0, 1])
