from __future__ import annotations


def run_pick(env, waypoints, steps_per_waypoint=80):
    """Execute supplied joint-space waypoints.

    Waypoints must be calibrated for the exact SO-101 XML and actuator ranges.
    No unverified Cartesian IK or grasp success is assumed here.
    """
    history = []
    for waypoint in waypoints:
        obs, reward, done, info = env.step(waypoint, n_steps=steps_per_waypoint)
        history.append((obs, reward, done, info))
    return history
