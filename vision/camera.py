from __future__ import annotations
import cv2
import mujoco


class SimulationCamera:
    def __init__(self, model, data, camera_name="overhead", width=640, height=480):
        self.model, self.data = model, data
        self.renderer = mujoco.Renderer(model, height=height, width=width)
        self.camera_name = camera_name

    def get_image(self):
        self.renderer.update_scene(self.data, camera=self.camera_name)
        # MuJoCo renderer returns RGB; OpenCV expects BGR.
        rgb = self.renderer.render()
        return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

    def close(self):
        self.renderer.close()
