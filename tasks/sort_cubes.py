from vision.detect_cubes import detect_cubes
from vision.coordinates import TableCoordinateMapper


def perceive_and_classify(image, mapper):
    results = []
    for detection in detect_cubes(image):
        item = dict(detection)
        item["world_xyz_approx"] = mapper.detection_to_world(detection)
        item["destination"] = {
            "blue": "blue_bin",
            "red": "red_bin",
            "green": "green_bin",
        }.get(detection["color"])
        results.append(item)
    return results
