# chessgame/game.py
from .board import Board
from .pieces import King

class Game:
    """Controls turns, move input, and basic win conditions."""
    def __init__(self):
        self.board = Board()
        self.turn = "white"

    def parse(self, text):
        """Convert input like 'e2 e4' into board coordinates."""
        cols = {'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7}
        try:
            start, end = text.split()
            sr, sc = 8 - int(start[1]), cols[start[0]]
            er, ec = 8 - int(end[1]), cols[end[0]]
            return sr, sc, er, ec
        except:
            return None

    def play(self):
        """Main game loop."""
        while True:
            self.board.print()
            print(f"{self.turn.capitalize()}'s move (e.g., e2 e4): ", end="")
            move = input().strip()
            parsed = self.parse(move)
            if not parsed:
                print("Invalid input! Format: e2 e4")
                continue

            sr, sc, er, ec = parsed
            piece = self.board.get(sr, sc)
            if not piece:
                print("No piece there!")
                continue
            if piece.color != self.turn:
                print("That's not your piece!")
                continue

            valid_moves = piece.get_moves(self.board, sr, sc)
            if (er, ec) not in valid_moves:
                print("Illegal move!")
                continue

            target = self.board.get(er, ec)
            if target and isinstance(target, King):
                print(f"{self.turn.capitalize()} wins! King captured.")
                self.board.move_piece(sr, sc, er, ec)
                self.board.print()
                break

            self.board.move_piece(sr, sc, er, ec)
            self.turn = "black" if self.turn == "white" else "white"
