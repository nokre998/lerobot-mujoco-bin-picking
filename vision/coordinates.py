from __future__ import annotations


class TableCoordinateMapper:
    """Approximate top-down mapping for a fixed overhead camera.

    This linear mapping is only a bootstrap. For accurate bin picking, calibrate
    a homography using at least four measured table points or use camera
    intrinsics + extrinsics and ray/plane intersection.
    """

    def __init__(self, width, height, x_min, x_max, y_min, y_max):
        self.width = float(width)
        self.height = float(height)
        self.x_min, self.x_max = float(x_min), float(x_max)
        self.y_min, self.y_max = float(y_min), float(y_max)

    def pixel_to_table(self, pixel):
        px, py = pixel
        x = self.x_min + (float(px) / self.width) * (self.x_max - self.x_min)
        # Image y grows down; table y is defined to grow up.
        y = self.y_max - (float(py) / self.height) * (self.y_max - self.y_min)
        return x, y

    def detection_to_world(self, detection, z=0.02):
        x, y = self.pixel_to_table(detection["pixel"])
        return (x, y, float(z))
