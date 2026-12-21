import math

from build123d import (
    Axis,
    BuildLine,
    BuildPart,
    BuildSketch,
    Line,
    Plane,
    Polyline,
    RadiusArc,
    fillet,
    insert,
    make_face,
    revolve,
)

BASE_BOTTOM_RADIUS = 11.0
BASE_RADIUS = 12.5
BASE_CHAMFER_HEIGHT = 1.5
BASE_WALL_HEIGHT = 4.0
COVE_RADIUS = 4.0
STEM_UPPER_RADIUS = 4.0
STEM_UPPER_HEIGHT = 16.0
STEM_REFERENCE_RADIUS = 6.5
STEM_REFERENCE_HEIGHT = 7.0
COLLAR_RADIUS = 5.75
COLLAR_HEIGHT = 17.75
HEAD_RADIUS = 6.5
HEAD_CENTER_HEIGHT = 23.5
HEAD_TOP_HEIGHT = 30.0
NECK_TOP_RADIUS = HEAD_RADIUS * math.sin(math.radians(45.0))
NECK_TOP_HEIGHT = HEAD_CENTER_HEIGHT - HEAD_RADIUS * math.cos(math.radians(45.0))

STEM_LINE_HEIGHT_AT_BASE_TOP = BASE_WALL_HEIGHT
STEM_LINE_RADIUS_AT_BASE_TOP = STEM_REFERENCE_RADIUS + (
    (STEM_LINE_HEIGHT_AT_BASE_TOP - STEM_REFERENCE_HEIGHT)
    * (STEM_UPPER_RADIUS - STEM_REFERENCE_RADIUS)
    / (STEM_UPPER_HEIGHT - STEM_REFERENCE_HEIGHT)
)


def pawn():
    with BuildSketch(Plane.XZ) as profile:
        with BuildLine():
            Polyline(
                (0, 0),
                (BASE_BOTTOM_RADIUS, 0),
                (BASE_RADIUS, BASE_CHAMFER_HEIGHT),
                (BASE_RADIUS, BASE_WALL_HEIGHT),
                (STEM_LINE_RADIUS_AT_BASE_TOP, BASE_WALL_HEIGHT),
                (STEM_UPPER_RADIUS, STEM_UPPER_HEIGHT),
                (COLLAR_RADIUS, COLLAR_HEIGHT),
                (NECK_TOP_RADIUS, NECK_TOP_HEIGHT),
            )
            RadiusArc(
                (NECK_TOP_RADIUS, NECK_TOP_HEIGHT),
                (0, HEAD_TOP_HEIGHT),
                -HEAD_RADIUS,
            )
            Line((0, HEAD_TOP_HEIGHT), (0, 0))
        make_face()
        cove_corner = [
            vertex
            for vertex in profile.vertices()
            if math.isclose(vertex.X, STEM_LINE_RADIUS_AT_BASE_TOP, abs_tol=1e-6)
            and math.isclose(vertex.Y, BASE_WALL_HEIGHT, abs_tol=1e-6)
        ][0]
        fillet(cove_corner, radius=COVE_RADIUS)

    with BuildPart() as part:
        insert(profile.sketch)
        revolve(axis=Axis.Z)

    return part.part
