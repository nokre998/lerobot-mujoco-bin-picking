def test_detection_imports():
    from vision.detect_cubes import detect_cubes
    import numpy as np
    image = np.zeros((100, 100, 3), dtype=np.uint8)
    assert detect_cubes(image) == []
