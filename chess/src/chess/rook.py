from build123d import (
    Axis,
    BuildLine,
    BuildPart,
    BuildSketch,
    Line,
    Plane,
    RadiusArc,
    Spline,
    ThreePointArc,
    insert,
    make_face,
    revolve,
)

TOTAL_HEIGHT = 35.15

BASE_EDGE_RADIUS = 8.3
FOOT_RIM_RADIUS = 8.65
FOOT_RIM_HEIGHT = 0.45
BASE_V_GROOVE_RADIUS = 8.35
BASE_V_GROOVE_HEIGHT = 3.65
BASE_BEAD_RADIUS = 8.975
BASE_BEAD_HEIGHT = 5.6
COVE_FLARE_RADIUS = 6.4
COVE_FLARE_HEIGHT = 11.5
SMALL_BEAD_RADIUS = 5.75
SMALL_BEAD_HEIGHT = 12.9
SHAFT_NECK_RADIUS = 4.0
SHAFT_NECK_HEIGHT = 20.2
SHOULDER_START_RADIUS = 4.05
SHOULDER_STEP_RADIUS = 5.0
SHOULDER_STEP_HEIGHT = 20.6
FIRST_TURRET_BEAD_RADIUS = 7.075
FIRST_TURRET_BEAD_HEIGHT = 24.6
TURRET_GROOVE_RADIUS = 6.65
TURRET_GROOVE_HEIGHT = 26.15
SECOND_TURRET_BEAD_RADIUS = 7.075
SECOND_TURRET_BEAD_HEIGHT = 27.7
TURRET_V_GROOVE_RADIUS = 6.7
TURRET_V_GROOVE_HEIGHT = 29.25
DRUM_RADIUS = 7.0
DRUM_START_HEIGHT = 29.7
DRUM_TOP_HEIGHT = 34.65
OUTER_LIP_RADIUS = 0.5
FLAT_RIM_RADIUS = 6.5
INNER_EDGE_START_RADIUS = 6.4
INNER_EDGE_RADIUS = 0.2
TOP_OPENING_RADIUS = 6.2
INNER_WALL_BOTTOM_HEIGHT = 34.6
DISH_CALIPER_RADIUS = 5.5
DISH_CALIPER_HEIGHT = 33.9
DISH_FLOOR_HEIGHT = 32.15
DIMPLE_RADIUS = 1.75
DIMPLE_BOTTOM_HEIGHT = 31.55


def rook():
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
                (8.72, 1.8),
                (8.67, 3.0),
                (BASE_V_GROOVE_RADIUS, BASE_V_GROOVE_HEIGHT),
                tangents=((0, 1), (-0.7, 0.7)),
            )
            Spline(
                (BASE_V_GROOVE_RADIUS, BASE_V_GROOVE_HEIGHT),
                (8.74, 4.4),
                (BASE_BEAD_RADIUS, BASE_BEAD_HEIGHT),
                (8.65, 7.0),
                (7.65, 9.0),
                (COVE_FLARE_RADIUS, COVE_FLARE_HEIGHT),
                tangents=((0.7, 0.7), (-0.35, 0.94)),
            )
            Spline(
                (COVE_FLARE_RADIUS, COVE_FLARE_HEIGHT),
                (6.5, 12.0),
                (SMALL_BEAD_RADIUS, SMALL_BEAD_HEIGHT),
                tangents=((0.2, 0.98), (-0.75, 0.66)),
            )
            Spline(
                (SMALL_BEAD_RADIUS, SMALL_BEAD_HEIGHT),
                (5.1, 14.5),
                (4.55, 16.8),
                (4.05, 19.3),
                (SHAFT_NECK_RADIUS, SHAFT_NECK_HEIGHT),
                (SHOULDER_START_RADIUS, SHOULDER_STEP_HEIGHT),
                tangents=((-0.45, 0.9), (0.1, 1)),
            )
            Line(
                (SHOULDER_START_RADIUS, SHOULDER_STEP_HEIGHT),
                (SHOULDER_STEP_RADIUS, SHOULDER_STEP_HEIGHT),
            )
            Spline(
                (SHOULDER_STEP_RADIUS, SHOULDER_STEP_HEIGHT),
                (5.85, 21.7),
                (6.65, 23.0),
                (FIRST_TURRET_BEAD_RADIUS, FIRST_TURRET_BEAD_HEIGHT),
                (6.95, 25.5),
                (TURRET_GROOVE_RADIUS, TURRET_GROOVE_HEIGHT),
                tangents=((0.5, 0.87), (-0.6, 0.8)),
            )
            Spline(
                (TURRET_GROOVE_RADIUS, TURRET_GROOVE_HEIGHT),
                (SECOND_TURRET_BEAD_RADIUS, SECOND_TURRET_BEAD_HEIGHT),
                (TURRET_V_GROOVE_RADIUS, TURRET_V_GROOVE_HEIGHT),
                tangents=((0.6, 0.8), (-0.6, 0.8)),
            )
            Spline(
                (TURRET_V_GROOVE_RADIUS, TURRET_V_GROOVE_HEIGHT),
                (DRUM_RADIUS, DRUM_START_HEIGHT),
                tangents=((0.7, 0.7), (0, 1)),
            )
            Line((DRUM_RADIUS, DRUM_START_HEIGHT), (DRUM_RADIUS, DRUM_TOP_HEIGHT))
            RadiusArc(
                (DRUM_RADIUS, DRUM_TOP_HEIGHT),
                (FLAT_RIM_RADIUS, TOTAL_HEIGHT),
                -OUTER_LIP_RADIUS,
            )
            Line(
                (FLAT_RIM_RADIUS, TOTAL_HEIGHT), (INNER_EDGE_START_RADIUS, TOTAL_HEIGHT)
            )
            RadiusArc(
                (INNER_EDGE_START_RADIUS, TOTAL_HEIGHT),
                (TOP_OPENING_RADIUS, TOTAL_HEIGHT - INNER_EDGE_RADIUS),
                -INNER_EDGE_RADIUS,
            )
            Line(
                (TOP_OPENING_RADIUS, TOTAL_HEIGHT - INNER_EDGE_RADIUS),
                (TOP_OPENING_RADIUS, INNER_WALL_BOTTOM_HEIGHT),
            )
            Spline(
                (TOP_OPENING_RADIUS, INNER_WALL_BOTTOM_HEIGHT),
                (DISH_CALIPER_RADIUS, DISH_CALIPER_HEIGHT),
                (4.5, 32.75),
                (3.3, 32.3),
                (DIMPLE_RADIUS, DISH_FLOOR_HEIGHT),
                tangents=((0, -1), (-1, 0)),
            )
            ThreePointArc(
                (DIMPLE_RADIUS, DISH_FLOOR_HEIGHT),
                (0.9, 31.69),
                (0, DIMPLE_BOTTOM_HEIGHT),
            )
            Line((0, DIMPLE_BOTTOM_HEIGHT), (0, 0))
        make_face()

    with BuildPart() as part:
        insert(profile.sketch)
        revolve(axis=Axis.Z)

    return part.part
