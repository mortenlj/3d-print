from math import atan2, degrees, sqrt

from build123d import (
    Axis,
    BuildLine,
    BuildPart,
    BuildSketch,
    EllipticalCenterArc,
    Line,
    Plane,
    Spline,
    insert,
    make_face,
    revolve,
)

TOTAL_HEIGHT = 50.45

BASE_EDGE_RADIUS = 8.25
FOOT_RIM_RADIUS = 8.65
FOOT_RIM_HEIGHT = 0.5
BASE_V_GROOVE_RADIUS = 8.0
BASE_V_GROOVE_HEIGHT = 4.8
BASE_BEAD_RADIUS = 8.82
BASE_BEAD_HEIGHT = 7.2
COVE_FLARE_RADIUS = 6.6
COVE_FLARE_HEIGHT = 11.7
SWELL_RADIUS = 5.65
SWELL_HEIGHT = 15.5
NECK_RADIUS = 3.65
NECK_START_HEIGHT = 21.8
NECK_END_HEIGHT = 22.5
COLLAR_RADIUS = 6.5
COLLAR_GROOVE_RADIUS = 6.35
COLLAR_GROOVE_HEIGHT = 26.2
COLLAR_TOP_HEIGHT = 29.5
HEAD_MAX_RADIUS = 7.15
HEAD_MAX_HEIGHT = 31.8
BALL_CREASE_RADIUS = 3.1
BALL_CREASE_HEIGHT = 45.35
BALL_RADIAL_SEMI_AXIS = 4.375
BALL_RISE = TOTAL_HEIGHT - BALL_CREASE_HEIGHT
BALL_VERTICAL_SEMI_AXIS = BALL_RISE / (
    1 + sqrt(1 - (BALL_CREASE_RADIUS / BALL_RADIAL_SEMI_AXIS) ** 2)
)
BALL_CENTER_HEIGHT = TOTAL_HEIGHT - BALL_VERTICAL_SEMI_AXIS
BALL_START_ANGLE = degrees(
    atan2(
        (BALL_CREASE_HEIGHT - BALL_CENTER_HEIGHT) / BALL_VERTICAL_SEMI_AXIS,
        BALL_CREASE_RADIUS / BALL_RADIAL_SEMI_AXIS,
    )
)


def bishop():
    with BuildSketch(Plane.XZ) as profile:
        with BuildLine():
            Line((0, 0), (BASE_EDGE_RADIUS, 0))
            Spline(
                (BASE_EDGE_RADIUS, 0),
                (FOOT_RIM_RADIUS, FOOT_RIM_HEIGHT),
                tangents=((1, 0), (0, 1)),
            )
            Spline(
                (FOOT_RIM_RADIUS, FOOT_RIM_HEIGHT),
                (8.75, 2.0),
                (8.7, 3.6),
                (BASE_V_GROOVE_RADIUS, BASE_V_GROOVE_HEIGHT),
                tangents=((0, 1), (-0.7, 0.7)),
            )
            Spline(
                (BASE_V_GROOVE_RADIUS, BASE_V_GROOVE_HEIGHT),
                (8.6, 5.8),
                (BASE_BEAD_RADIUS, BASE_BEAD_HEIGHT),
                (8.6, 8.6),
                (7.85, 9.85),
                (COVE_FLARE_RADIUS, COVE_FLARE_HEIGHT),
                tangents=((0.7, 0.7), (-0.45, 0.89)),
            )
            Spline(
                (COVE_FLARE_RADIUS, COVE_FLARE_HEIGHT),
                (6.25, 12.8),
                (6.1, 13.8),
                (SWELL_RADIUS, SWELL_HEIGHT),
                tangents=((-0.45, 0.89), (-0.4, 0.92)),
            )
            Spline(
                (SWELL_RADIUS, SWELL_HEIGHT),
                (4.7, 18.0),
                (4.0, 20.2),
                (NECK_RADIUS, NECK_START_HEIGHT),
                (NECK_RADIUS, NECK_END_HEIGHT),
                tangents=((-0.4, 0.92), (0, 1)),
            )
            Line((NECK_RADIUS, NECK_END_HEIGHT), (COLLAR_RADIUS, NECK_END_HEIGHT))
            Spline(
                (COLLAR_RADIUS, NECK_END_HEIGHT),
                (6.9, 24.0),
                (COLLAR_GROOVE_RADIUS, COLLAR_GROOVE_HEIGHT),
                tangents=((0.7, 0.7), (-0.6, 0.8)),
            )
            Spline(
                (COLLAR_GROOVE_RADIUS, COLLAR_GROOVE_HEIGHT),
                (6.9, 27.6),
                (COLLAR_GROOVE_RADIUS, COLLAR_TOP_HEIGHT),
                tangents=((0.6, 0.8), (-0.6, 0.8)),
            )
            Spline(
                (COLLAR_GROOVE_RADIUS, COLLAR_TOP_HEIGHT),
                (6.95, 30.4),
                (HEAD_MAX_RADIUS, HEAD_MAX_HEIGHT),
                (7.0, 33.5),
                (6.5, 35.2),
                (5.7, 37.0),
                (4.8, 39.0),
                (4.1, 41.0),
                (3.55, 43.0),
                (BALL_CREASE_RADIUS, BALL_CREASE_HEIGHT),
                tangents=((0.6, 0.8), (-0.2, 0.98)),
                tangent_scalars=(1.0, 1.0),
            )
            EllipticalCenterArc(
                (0, BALL_CENTER_HEIGHT),
                BALL_RADIAL_SEMI_AXIS,
                BALL_VERTICAL_SEMI_AXIS,
                start_angle=BALL_START_ANGLE,
                arc_size=90 - BALL_START_ANGLE,
            )
            Line((0, TOTAL_HEIGHT), (0, 0))
        make_face()

    with BuildPart() as part:
        insert(profile.sketch)
        revolve(axis=Axis.Z)

    return part.part
