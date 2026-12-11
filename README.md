# SO-101 LeRobot + MuJoCo + OpenCV Bin Picking

Simulation-first starter project for a SO-101 arm. The robot geometry and meshes are fetched from
TheRobotStudio/SO-ARM100 (SO-101 model). The project code provides a MuJoCo task scene, camera
rendering, OpenCV colour-blob detection, a simple image-to-table coordinate mapping, joint-space
control, pick/place task scaffolding, Gymnasium-style environment methods, and a LeRobot-shaped
observation/action bridge.

> Important: this is a research starter, not a validated real-robot controller. Joint calibration,
> actuator names, camera calibration, grasp force and waypoint values must be checked in simulation
> before using real hardware. Do not connect this controller to a physical robot without safeguards.

## 1. Requirements

Recommended: Windows 11 x64, Python 3.12, Git, Visual Studio Code. Use PowerShell.
MuJoCo's Python package provides the simulator; a separate MuJoCo installer is not required.

Install Git and Python 3.12 first. Verify:
```powershell
git --version
py -3.12 --version
```

## 2. Create the environment

```powershell
cd C:\studies\lerobot-mujoco-bin-picking
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

LeRobot can have platform/PyTorch dependency constraints. If its installation fails, first install
the simulation dependencies without LeRobot:
```powershell
pip install "mujoco>=3.2,<4" numpy opencv-python PyYAML gymnasium pytest
```
The simulator and bridge modules in this project do not require importing LeRobot at runtime.
Install LeRobot separately using its current official installation guide:
https://huggingface.co/docs/lerobot/installation

## 3. Download the real SO-101 model assets

Run from the project root:
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\setup_assets.ps1
```
This clones the upstream model repository into `assets/upstream`. The scene references:
`assets/upstream/Simulation/SO101/so101_new_calib.xml`.

If the upstream repository changes its folder structure, inspect:
`assets/upstream/Simulation/SO101/` and update `ROBOT_XML` in `config/robot.yaml`.

Model source and calibration notes:
https://github.com/TheRobotStudio/SO-ARM100/tree/main/Simulation/SO101

## 4. Run checks

```powershell
python scripts/check_install.py
python -m pytest -q
```

## 5. Launch simulation

```powershell
python main.py
```
A MuJoCo viewer should open. Close the viewer to exit.

Camera-only test:
```powershell
python scripts/test_camera.py
```

OpenCV detection test using a rendered frame:
```powershell
python scripts/test_vision.py
```

## 6. Important joint names

The SO-101 commonly uses these six logical joints:
- `shoulder_pan`
- `shoulder_lift`
- `elbow_flex`
- `wrist_flex`
- `wrist_roll`
- `gripper`

The exact actuator names are read from the loaded XML. The program prints all actuator and joint names.
If an actuator name differs, edit `config/robot.yaml` (`actuator_names`).

## 7. What is implemented / what is next

Implemented:
- real upstream SO-101 MJCF/mesh asset download;
- MuJoCo scene with tabletop, coloured cubes, bins and overhead camera;
- simulator wrapper and camera renderer;
- OpenCV HSV colour segmentation;
- approximate pinhole pixel-to-table conversion;
- joint-position action interface;
- LeRobot-shaped observation/action adapter;
- pick/place/sort task scaffolding;
- basic tests.

Next engineering stages:
1. Confirm the actual SO-101 XML actuator/joint names and limits.
2. Calibrate the overhead camera against known table points.
3. Determine end-effector site and implement/test inverse kinematics.
4. Tune grasp geometry, friction and gripper mapping.
5. Record teleoperation demonstrations and train ACT/another policy with LeRobot.
6. Validate on hardware only after independent safety review.

## License / attribution

The SO-101 model assets are fetched from TheRobotStudio/SO-ARM100. Keep the upstream license
and attribution files in `assets/upstream`. Project-specific Python code is a separate contribution.
