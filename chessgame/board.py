# chessgame/board.py
from .pieces import Pawn, Rook, Knight, Bishop, Queen, King

class Board:
    """Holds the 8x8 grid of pieces and controls piece movement."""
    def __init__(self):
        self.grid = self.make_starting_board()

    def make_starting_board(self):
        grid = [[None]*8 for _ in range(8)]
        W, B = "white", "black"
        for c in range(8):
            grid[6][c] = Pawn(W)
            grid[1][c] = Pawn(B)
        order = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for c, piece in enumerate(order):
            grid[7][c] = piece(W)
            grid[0][c] = piece(B)
        return grid

    def print(self):
        print("  a b c d e f g h")
        for r, row in enumerate(self.grid):
            line = []
            for piece in row:
                if piece is None:
                    line.append(".")
                else:
                    sym = piece.symbol
                    line.append(sym.upper() if piece.color == "white" else sym.lower())
            print(8 - r, " ".join(line), 8 - r)
        print("  a b c d e f g h\n")

    def in_bounds(self, r, c):
        return 0 <= r < 8 and 0 <= c < 8

    def get(self, r, c):
        if self.in_bounds(r, c):
            return self.grid[r][c]
        return None

    def move_piece(self, sr, sc, er, ec):
        piece = self.grid[sr][sc]
        self.grid[er][ec] = piece
        self.grid[sr][sc] = None
