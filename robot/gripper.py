class Gripper:
    """Thin gripper actuator wrapper. Confirm the XML control range before tuning."""

    def __init__(self, controller, actuator_name="gripper",
                 open_value=0.5, close_value=0.0):
        self.controller = controller
        self.actuator_name = actuator_name
        self.open_value = float(open_value)
        self.close_value = float(close_value)

    def open(self):
        self.controller.set_targets({self.actuator_name: self.open_value})

    def close(self):
        self.controller.set_targets({self.actuator_name: self.close_value})

    def set(self, value):
        self.controller.set_targets({self.actuator_name: float(value)})
