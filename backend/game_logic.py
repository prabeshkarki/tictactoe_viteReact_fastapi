import random

class Game:
    def __init__(self):
        self.board = [""] * 9
        self.current_player = "X"

    def make_move(self, position):
        if self.board[position] == "":
            self.board[position] = self.current_player
            self.current_player = "O" if self.current_player == "X" else "X"
            return True
        return False
    
    def check_winner(self):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for w in wins:
            if self.board[w[0]] == self.board[w[1]] == self.board[w[2]] != "":
                return self.board[w[0]]
        if "" not in self.board:
            return "Draw"
        return None
    
    # # simple AI with random choice 
    # def ai_move(self):
    #     empty = [i for i, v in enumerate(self.board) if v == ""]
    #     if empty:
    #         move = random.choice(empty)
    #         self.make_move(move)

    def ai_move(self):
        def minmax(board, depth, is_maximizing):
            winner = self.check_winner_for(board)
            if winner == "O":
                return 1
            elif winner == "X":
                return -1
            elif "" not in board:
                return 0
            
            if is_maximizing:
                best = -float("inf")
                for i in range(9):
                    if board[i] == "":
                        board[i] = "O"
                        score = minmax(board, depth + 1, False)
                        board[i] = ""
                        best = max(best, score)
                return best
            else:
                best = float("inf")
                for i in range(9):
                    if board[i] == "":
                        board[i] = "X"
                        score = minmax(board, depth + 1, True)
                        board[i] = ""
                        best = min(best, score)
                return best
        
        best_score = -float("inf")
        move = None
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                score = minmax(self.board, 0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    move = i
        if move is not None:
            self.make_move(move)
    def check_winner_for(self, board):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for w in wins:
            if board[w[0]] == board[w[1]] == board[w[2]] != "":
                return board[w[0]]
        if "" not in board:
            return "Draw"
        return None