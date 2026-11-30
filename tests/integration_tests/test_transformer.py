from shapely.geometry import Polygon

from geo_extensions import Transformer, split_polygon_on_antimeridian_ccw
from geo_extensions.transformations import filter_polygon_by_width


def test_split_filter_default():
    transformer = Transformer(
        [
            split_polygon_on_antimeridian_ccw,
            filter_polygon_by_width(),
        ]
    )
    polygons = [
        Polygon(
            [
                (170, 1),
                (170, 0),
                (-179.999, 0),
                (-179.999, 1),
                (170, 1),
            ]
        ),
    ]

    assert transformer.transform(polygons) == [
        Polygon(
            [
                (180, 0),
                (180, 1),
                (170, 1),
                (170, 0),
                (180, 0),
            ]
        )
    ]


def test_split_filter_default_thin_polygon():
    transformer = Transformer(
        [
            split_polygon_on_antimeridian_ccw,
            filter_polygon_by_width(),
        ]
    )
    polygons = [
        Polygon(
            [
                (180, 1),
                (180, 0),
                (-179.999, 0),
                (-179.999, 1),
                (180, 1),
            ]
        ),
    ]

    assert transformer.transform(polygons) == []
