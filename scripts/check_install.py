import importlib
import sys

modules = ["mujoco", "cv2", "numpy", "yaml", "gymnasium", "lerobot"]
for name in modules:
    try:
        module = importlib.import_module(name)
        print(f"[OK] {name}: {getattr(module, '__version__', 'imported')}")
    except Exception as exc:
        print(f"[FAIL] {name}: {type(exc).__name__}: {exc}")
print("Python:", sys.version)
