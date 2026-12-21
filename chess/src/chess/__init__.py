from pathlib import Path

from build123d import export_stl

from chess.pawn import pawn

MODELS_DIRECTORY = Path("models")
PAWN_STL_PATH = MODELS_DIRECTORY / "pawn.stl"


def main() -> None:
    MODELS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    export_stl(pawn(), str(PAWN_STL_PATH))
