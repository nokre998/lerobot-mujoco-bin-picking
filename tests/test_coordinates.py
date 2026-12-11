from vision.coordinates import TableCoordinateMapper


def test_pixel_to_table_corners():
    mapper = TableCoordinateMapper(640, 480, 0.1, 0.4, -0.2, 0.2)
    assert mapper.pixel_to_table((0, 0)) == (0.1, 0.2)
    assert mapper.pixel_to_table((640, 480)) == (0.4, -0.2)
