from __future__ import annotations
import numpy as np


def normalize_action(action, expected_size=6):
    values = np.asarray(action, dtype=np.float32).reshape(-1)
    if values.size != expected_size:
        raise ValueError(f"Expected {expected_size} action values, got {values.size}")
    return np.clip(values, -1.0, 1.0)


def normalized_to_joint_targets(action, joint_limits):
    """Map [-1, 1] action values into per-joint [low, high] limits."""
    action = normalize_action(action, len(joint_limits))
    return {
        name: float(low + (value + 1.0) * 0.5 * (high - low))
        for value, (name, (low, high)) in zip(action, joint_limits.items())
    }
