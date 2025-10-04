class Board:
    def __init__(self, size=4):
        self.size = size
        self.board = self.initialize_board()

    def initialize_board(self):
        board = [[0] * self.size for _ in range(self.size)]
        self.add_new_tile(board)
        self.add_new_tile(board)
        return board

    def add_new_tile(self, board):
        import random
        empty_tiles = [(i, j) for i in range(self.size) for j in range(self.size) if board[i][j] == 0]
        if empty_tiles:
            i, j = random.choice(empty_tiles)
            board[i][j] = 2 if random.random() < 0.9 else 4

    def display(self):
        for row in self.board:
            print("\t".join(str(num) if num != 0 else '.' for num in row))
        print()

    def get_board(self):
        return self.board

    def reset_board(self):
        self.board = self.initialize_board()

    def compress(self, row):
        """Slide all non-zero elements to the left."""
        new_row = [num for num in row if num != 0]
        new_row += [0] * (self.size - len(new_row))
        return new_row

    def merge(self, row):
        """Merge tiles in a row."""
        for i in range(self.size - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        new_board = []
        for row in self.board:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            if final != row:
                moved = True
            new_board.append(final)
        if moved:
            self.add_new_tile(new_board)
        self.board = new_board
        return moved

    def move_right(self):
        self.board = [row[::-1] for row in self.board]
        moved = self.move_left()
        self.board = [row[::-1] for row in self.board]
        return moved

    def transpose(self):
        self.board = [list(row) for row in zip(*self.board)]

    def move_up(self):
        self.transpose()
        moved = self.move_left()
        self.transpose()
        return moved

    def move_down(self):
        self.transpose()
        moved = self.move_right()
        self.transpose()