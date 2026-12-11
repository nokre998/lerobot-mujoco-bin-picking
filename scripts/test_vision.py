from pathlib import Path
import cv2
from lerobot_bridge.environment import SO101Environment
from vision.detect_cubes import detect_cubes, draw_detections

ROOT = Path(__file__).resolve().parents[1]


def main():
    env = SO101Environment(scene_path=ROOT / "simulation" / "scene.xml")
    try:
        obs = env.reset()
        image = obs["observation.images.overhead"]
        detections = detect_cubes(image)
        print("Detections:", detections)
        preview = draw_detections(image, detections)
        cv2.imshow("OpenCV cube detection", preview)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    finally:
        env.close()


if __name__ == "__main__":
    main()
