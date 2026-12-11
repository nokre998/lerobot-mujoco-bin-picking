def run_place(env, waypoints, steps_per_waypoint=80):
    history = []
    for waypoint in waypoints:
        history.append(env.step(waypoint, n_steps=steps_per_waypoint))
    return history
