from pathlib import Path
import yaml
import mujoco
import mujoco.viewer

ROOT = Path(__file__).resolve().parent


def main():
    sim_cfg = yaml.safe_load((ROOT / "config" / "simulation.yaml").read_text(encoding="utf-8"))
    scene = ROOT / sim_cfg["scene_xml"]
    model = mujoco.MjModel.from_xml_path(str(scene))
    data = mujoco.MjData(model)

    print("\nSO-101 BIN PICKING SIMULATION")
    print("MuJoCo:", mujoco.__version__)
    print("Actuators:", [model.actuator(i).name for i in range(model.nu)])
    print("Joints:", [model.joint(i).name for i in range(model.njnt)])
    print("Sites:", [model.site(i).name for i in range(model.nsite)])
    print("\nViewer started. Close the viewer window to stop.")

    with mujoco.viewer.launch_passive(model, data) as viewer:
        while viewer.is_running():
            mujoco.mj_step(model, data)
            viewer.sync()


if __name__ == "__main__":
    main()
