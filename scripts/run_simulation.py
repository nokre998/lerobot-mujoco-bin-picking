from pathlib import Path
import sys
import mujoco
import mujoco.viewer

ROOT = Path(__file__).resolve().parents[1]
SCENE = ROOT / "simulation" / "scene.xml"


def main():
    model = mujoco.MjModel.from_xml_path(str(SCENE))
    data = mujoco.MjData(model)
    print("MuJoCo model loaded.")
    print("nq =", model.nq, "nv =", model.nv, "nu =", model.nu)
    print("Actuators:", [model.actuator(i).name for i in range(model.nu)])
    print("Joints:", [model.joint(i).name for i in range(model.njnt)])
    print("Sites:", [model.site(i).name for i in range(model.nsite)])
    with mujoco.viewer.launch_passive(model, data) as viewer:
        while viewer.is_running():
            mujoco.mj_step(model, data)
            viewer.sync()


if __name__ == "__main__":
    main()
