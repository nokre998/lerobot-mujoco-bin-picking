def test_damped_least_squares_shape():
    import numpy as np
    from robot.kinematics import damped_least_squares_step
    j = np.eye(3, 6)
    error = np.array([0.1, 0.0, -0.1])
    result = damped_least_squares_step(j, error)
    assert result.shape == (6,)
