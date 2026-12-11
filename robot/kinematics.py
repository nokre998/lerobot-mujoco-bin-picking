from __future__ import annotations
import numpy as np


def damped_least_squares_step(jacobian: np.ndarray, error: np.ndarray,
                              damping: float = 0.05) -> np.ndarray:
    """Compute a numerically stable differential IK step.

    The caller must provide a Jacobian for a known end-effector site and a
    matching Cartesian error. This helper does not guess the SO-101 site name.
    """
    j = np.asarray(jacobian, dtype=float)
    e = np.asarray(error, dtype=float)
    return j.T @ np.linalg.solve(j @ j.T + damping**2 * np.eye(j.shape[0]), e)


def get_site_position(model, data, site_name: str) -> np.ndarray:
    try:
        site_id = model.site(site_name).id
    except KeyError as exc:
        names = [model.site(i).name for i in range(model.nsite)]
        raise KeyError(f"Site '{site_name}' not found. Available sites: {names}") from exc
    return data.site_xpos[site_id].copy()


def list_sites(model):
    return [model.site(i).name for i in range(model.nsite)]
