# chessgame/pieces.py

class Piece:
    """Base class for all chess pieces."""
    def __init__(self, color):
        self.color = color

    def get_moves(self, board, r, c):
        """Return list of valid (row, col) moves."""
        return []

    def enemy(self):
        """Return opposite color string."""
        return "white" if self.color == "black" else "black"


class Pawn(Piece):
    symbol = "P"

    def get_moves(self, board, r, c):
        moves = []
        direction = -1 if self.color == "black" else 1
        next_r = r - direction
        # Move forward
        if board.in_bounds(next_r, c) and board.get(next_r, c) is None:
            moves.append((next_r, c))
        # Captures
        for dc in [-1, 1]:
            nr, nc = next_r, c + dc
            if board.in_bounds(nr, nc):
                target = board.get(nr, nc)
                if target and target.color != self.color:
                    moves.append((nr, nc))
        return moves


class Rook(Piece):
    symbol = "R"

    def get_moves(self, board, r, c):
        moves = []
        for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
            nr, nc = r + dr, c + dc
            while board.in_bounds(nr, nc):
                target = board.get(nr, nc)
                if target is None:
                    moves.append((nr, nc))
                elif target.color != self.color:
                    moves.append((nr, nc))
                    break
                else:
                    break
                nr += dr
                nc += dc
        return moves


class Bishop(Piece):
    symbol = "B"

    def get_moves(self, board, r, c):
        moves = []
        for dr, dc in [(1,1), (1,-1), (-1,1), (-1,-1)]:
            nr, nc = r + dr, c + dc
            while board.in_bounds(nr, nc):
                target = board.get(nr, nc)
                if target is None:
                    moves.append((nr, nc))
                elif target.color != self.color:
                    moves.append((nr, nc))
                    break
                else:
                    break
                nr += dr
                nc += dc
        return moves


class Queen(Piece):
    symbol = "Q"

    def get_moves(self, board, r, c):
        moves = []
        for dr, dc in [
            (1,0), (-1,0), (0,1), (0,-1),
            (1,1), (1,-1), (-1,1), (-1,-1)
        ]:
            nr, nc = r + dr, c + dc
            while board.in_bounds(nr, nc):
                target = board.get(nr, nc)
                if target is None:
                    moves.append((nr, nc))
                elif target.color != self.color:
                    moves.append((nr, nc))
                    break
                else:
                    break
                nr += dr
                nc += dc
        return moves


class Knight(Piece):
    symbol = "N"

    def get_moves(self, board, r, c):
        moves = []
        for dr, dc in [
            (2,1), (2,-1), (-2,1), (-2,-1),
            (1,2), (1,-2), (-1,2), (-1,-2)
        ]:
            nr, nc = r + dr, c + dc
            if board.in_bounds(nr, nc):
                target = board.get(nr, nc)
                if target is None or target.color != self.color:
                    moves.append((nr, nc))
        return moves


class King(Piece):
    symbol = "K"

    def get_moves(self, board, r, c):
        moves = []
        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if board.in_bounds(nr, nc):
                    target = board.get(nr, nc)
                    if target is None or target.color != self.color:
                        moves.append((nr, nc))
        return moves
