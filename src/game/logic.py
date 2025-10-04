import random
import copy

class Game2048:
    def __init__(self):
        self.size = 4
        self.board = [[0] * self.size for _ in range(self.size)]
        self.score = 0  # Add this line
        self.add_random_tile()
        self.add_random_tile()

    def add_random_tile(self):
        empty = [(i, j) for i in range(self.size) for j in range(self.size) if self.board[i][j] == 0]
        if empty:
            i, j = random.choice(empty)
            self.board[i][j] = 2 if random.random() < 0.9 else 4

    def move(self, direction):
        original = copy.deepcopy(self.board)
        if direction == "up":
            self.board = self.transpose(self.board)
            moved = self.compress_and_merge()
            self.board = self.transpose(self.board)
        elif direction == "down":
            self.board = self.transpose(self.board)
            self.board = [row[::-1] for row in self.board]
            moved = self.compress_and_merge()
            self.board = [row[::-1] for row in self.board]
            self.board = self.transpose(self.board)
        elif direction == "left":
            moved = self.compress_and_merge()
        elif direction == "right":
            self.board = [row[::-1] for row in self.board]
            moved = self.compress_and_merge()
            self.board = [row[::-1] for row in self.board]
        else:
            return False

        if moved and self.board != original:
            self.add_random_tile()
            return True
        return False

    def compress_and_merge(self):
        moved = False
        new_board = []
        for row in self.board:
            new_row = [num for num in row if num != 0]
            i = 0
            while i < len(new_row) - 1:
                if new_row[i] == new_row[i + 1]:
                    new_row[i] *= 2
                    self.score += new_row[i]  # Add to score
                    new_row[i + 1] = 0
                    i += 1
                i += 1
            new_row = [num for num in new_row if num != 0]
            new_row += [0] * (self.size - len(new_row))
            if new_row != row:
                moved = True
            new_board.append(new_row)
        self.board = new_board
        return moved

    def transpose(self, board):
        return [list(row) for row in zip(*board)]

    def is_game_over(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    return False
                if i < self.size - 1 and self.board[i][j] == self.board[i + 1][j]:
                    return False
                if j < self.size - 1 and self.board[i][j] == self.board[i][j + 1]:
                    return False
        return True