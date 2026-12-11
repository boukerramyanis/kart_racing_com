from model.road_tile import RoadTile
from constants import TILE_SIZE

class Circuit:
    """Grille du circuit : grid[row][col] donne une case (RoadTile)."""

    def __init__(self,  grid: list[list[RoadTile]]):
        self.grid = grid  # liste de lignes de RoadTile
        self.rows = len(grid)  # nombre de lignes (72)
        self.cols = len(grid[0]) if grid else 0  # nombre de colonnes (128)

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Case (col, row), ou None si elle est hors de la grille."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Case sous un point en pixels (position divisée par TILE_SIZE)."""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Largeur du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Hauteur du circuit en pixels."""
        return self.rows * TILE_SIZE
