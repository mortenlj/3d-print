from pathlib import Path

from build123d import export_stl

from chess.bishop import bishop
from chess.pawn import pawn
from chess.rook import rook

MODELS_DIRECTORY = Path("models")
PAWN_STL_PATH = MODELS_DIRECTORY / "pawn.stl"
ROOK_STL_PATH = MODELS_DIRECTORY / "rook.stl"
BISHOP_STL_PATH = MODELS_DIRECTORY / "bishop.stl"


def main() -> None:
    MODELS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    export_stl(pawn(), str(PAWN_STL_PATH))
    export_stl(rook(), str(ROOK_STL_PATH))
    export_stl(bishop(), str(BISHOP_STL_PATH))
