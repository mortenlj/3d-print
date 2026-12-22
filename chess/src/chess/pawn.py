from build123d import (
    Axis,
    BuildLine,
    BuildPart,
    BuildSketch,
    Line,
    Plane,
    Spline,
    fillet,
    insert,
    make_face,
    revolve,
)

TOTAL_HEIGHT = 30.25

BOTTOM_EDGE_RADIUS = 7.7
FOOT_BEAD_RADIUS = 8.1
FOOT_BEAD_HEIGHT = 1.6
V_GROOVE_RADIUS = 7.3
V_GROOVE_HEIGHT = 2.4
BULGE_RADIUS = 7.9
BULGE_HEIGHT = 5.1
SHELF_RADIUS = 5.85
SHELF_START_HEIGHT = 9.4
SHELF_END_HEIGHT = 10.2
DIP_RADIUS = 5.5
DIP_START_HEIGHT = 10.3
DIP_END_HEIGHT = 11.5
NECK_RADIUS = 3.5
NECK_HEIGHT = 16.5
COLLAR_RADIUS = 5.85
COLLAR_HEIGHT = 18.4
HEAD_CREASE_RADIUS = 4.35
HEAD_CREASE_HEIGHT = 21.4
HEAD_EQUATOR_RADIUS = 5.85
HEAD_EQUATOR_HEIGHT = 24.9


def pawn():
    with BuildSketch(Plane.XZ) as profile:
        with BuildLine():
            Line((0, 0), (BOTTOM_EDGE_RADIUS, 0))
            Spline(
                (BOTTOM_EDGE_RADIUS, 0),
                (7.95, 0.4),
                (FOOT_BEAD_RADIUS, 1.0),
                (FOOT_BEAD_RADIUS, FOOT_BEAD_HEIGHT),
                tangents=((0.05, 1.0), (0.0, 1.0)),
            )
            Spline(
                (FOOT_BEAD_RADIUS, FOOT_BEAD_HEIGHT),
                (7.85, 2.0),
                (V_GROOVE_RADIUS, V_GROOVE_HEIGHT),
                tangents=((0.0, 1.0), (-1.0, 0.45)),
            )
            Spline(
                (V_GROOVE_RADIUS, V_GROOVE_HEIGHT),
                (7.6, 3.4),
                (BULGE_RADIUS, BULGE_HEIGHT),
                tangents=((0.6, 1.0), (-0.25, 1.0)),
            )
            Spline(
                (BULGE_RADIUS, BULGE_HEIGHT),
                (7.2, 6.8),
                (6.5, 8.5),
                (SHELF_RADIUS, SHELF_START_HEIGHT),
                tangents=((-0.25, 1.0), (0.0, 1.0)),
            )
            Line(
                (SHELF_RADIUS, SHELF_START_HEIGHT),
                (SHELF_RADIUS, SHELF_END_HEIGHT),
            )
            Spline(
                (SHELF_RADIUS, SHELF_END_HEIGHT),
                (DIP_RADIUS, DIP_START_HEIGHT),
                tangents=((0.0, 1.0), (0.0, 1.0)),
                tangent_scalars=(0.1, 0.1),
            )
            Line(
                (DIP_RADIUS, DIP_START_HEIGHT),
                (DIP_RADIUS, DIP_END_HEIGHT),
            )
            Spline(
                (DIP_RADIUS, DIP_END_HEIGHT),
                (5.45, 12.0),
                (4.9, 12.9),
                (4.1, 14.8),
                (NECK_RADIUS, NECK_HEIGHT),
                tangents=((0.0, 1.0), (0.0, 1.0)),
            )
            Spline(
                (NECK_RADIUS, NECK_HEIGHT),
                (4.0, 17.3),
                (5.0, 17.9),
                (COLLAR_RADIUS, COLLAR_HEIGHT),
                tangents=((0.0, 1.0), (0.0, 1.0)),
            )
            Spline(
                (COLLAR_RADIUS, COLLAR_HEIGHT),
                (5.75, 19.4),
                (5.2, 20.4),
                (HEAD_CREASE_RADIUS, HEAD_CREASE_HEIGHT),
                tangents=((0.0, 1.0), (-1.0, 0.45)),
            )
            Spline(
                (HEAD_CREASE_RADIUS, HEAD_CREASE_HEIGHT),
                (4.7, 22.4),
                (5.45, 23.8),
                (HEAD_EQUATOR_RADIUS, HEAD_EQUATOR_HEIGHT),
                tangents=((0.45, 1.0), (0.0, 1.0)),
            )
            Spline(
                (HEAD_EQUATOR_RADIUS, HEAD_EQUATOR_HEIGHT),
                (5.6, 26.8),
                (4.7, 28.2),
                (3.0, 29.5),
                (0, TOTAL_HEIGHT),
                tangents=((0.0, 1.0), (-1.0, 0.0)),
            )
            Line((0, TOTAL_HEIGHT), (0, 0))
        make_face()
        bottom_outer_corner = [
            vertex
            for vertex in profile.vertices()
            if abs(vertex.X - BOTTOM_EDGE_RADIUS) < 0.05 and abs(vertex.Y) < 0.05
        ][0]
        fillet(bottom_outer_corner, radius=0.25)

    with BuildPart() as part:
        insert(profile.sketch)
        revolve(axis=Axis.Z)

    return part.part
