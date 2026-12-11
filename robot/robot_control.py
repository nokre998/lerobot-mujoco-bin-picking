from __future__ import annotations
import numpy as np


class RobotController:
    """Position-actuator controller for the six SO-101 logical joints."""

    def __init__(self, model, data, actuator_names):
        self.model = model
        self.data = data
        self.actuator_ids = {}
        for name in actuator_names:
            try:
                self.actuator_ids[name] = model.actuator(name).id
            except KeyError:
                print(f"[WARN] Actuator not found in XML: {name}")

        if not self.actuator_ids:
            available = [model.actuator(i).name for i in range(model.nu)]
            raise RuntimeError(f"No configured actuators found. XML actuators: {available}")

    def set_targets(self, targets: dict[str, float]):
        for name, value in targets.items():
            actuator_id = self.actuator_ids.get(name)
            if actuator_id is None:
                continue
            lo, hi = self.model.actuator_ctrlrange[actuator_id]
            self.data.ctrl[actuator_id] = np.clip(float(value), lo, hi)

    def set_vector(self, values):
        names = list(self.actuator_ids)
        values = np.asarray(values, dtype=float).ravel()
        for name, value in zip(names, values):
            self.set_targets({name: value})

    def actuator_names(self):
        return list(self.actuator_ids)
