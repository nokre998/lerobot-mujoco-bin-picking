from __future__ import annotations
from pathlib import Path
import yaml
import mujoco
from vision.camera import SimulationCamera
from lerobot_bridge.observation import make_observation
from robot.robot_control import RobotController


class SO101Environment:
    """Small simulator wrapper exposing reset/step/get_observation/send_action."""

    def __init__(self, scene_path="simulation/scene.xml",
                 camera_name="overhead", width=640, height=480,
                 actuator_names=None, max_steps=5000):
        self.model = mujoco.MjModel.from_xml_path(str(Path(scene_path).resolve()))
        self.data = mujoco.MjData(self.model)
        self.controller = RobotController(
            self.model, self.data,
            actuator_names or ["shoulder_pan", "shoulder_lift", "elbow_flex",
                               "wrist_flex", "wrist_roll", "gripper"]
        )
        self.camera = SimulationCamera(self.model, self.data, camera_name, width, height)
        self.max_steps = max_steps
        self.steps = 0

    def reset(self):
        mujoco.mj_resetData(self.model, self.data)
        self.steps = 0
        mujoco.mj_forward(self.model, self.data)
        return self.get_observation()

    def step(self, targets, n_steps=20):
        self.controller.set_targets(targets)
        for _ in range(int(n_steps)):
            mujoco.mj_step(self.model, self.data)
        self.steps += int(n_steps)
        return self.get_observation(), 0.0, self.steps >= self.max_steps, {
            "is_success": False
        }

    def send_action(self, targets, n_steps=20):
        return self.step(targets, n_steps)

    def get_observation(self):
        image = self.camera.get_image()
        joint_positions = self.data.qpos[:min(6, self.model.nq)].copy()
        return make_observation(image, joint_positions)

    def close(self):
        self.camera.close()
