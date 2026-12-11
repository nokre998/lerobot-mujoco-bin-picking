from pathlib import Path
import cv2
from lerobot_bridge.environment import SO101Environment

ROOT = Path(__file__).resolve().parents[1]


def main():
    env = SO101Environment(scene_path=ROOT / "simulation" / "scene.xml")
    try:
        obs = env.reset()
        image = obs["observation.images.overhead"]
        output = ROOT / "outputs"
        output.mkdir(exist_ok=True)
        path = output / "camera_test.png"
        cv2.imwrite(str(path), image)
        print("Saved:", path)
        cv2.imshow("SO-101 overhead camera", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    finally:
        env.close()


if __name__ == "__main__":
    main()
