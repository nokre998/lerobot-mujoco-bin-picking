from __future__ import annotations
import numpy as np


def make_observation(image, joint_positions):
    """Return a LeRobot-style observation payload.

    This is a project-local adapter, not a claim that it is a registered
    official LeRobot robot plugin. Pixels are HWC uint8; state is float32.
    """
    return {
        "observation.images.overhead": np.asarray(image, dtype=np.uint8),
        "observation.state": np.asarray(joint_positions, dtype=np.float32),
    }
