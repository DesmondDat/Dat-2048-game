import tkinter as tk
from tkinter import messagebox

# Warm color palette for tiles
TILE_COLORS = {
    0: "#cdc1b4",
    2: "#eee4da",
    4: "#ede0c8",
    8: "#f2b179",
    16: "#f59563",
    32: "#f67c5f",
    64: "#f65e3b",
    128: "#edcf72",
    256: "#edcc61",
    512: "#edc850",
    1024: "#edc53f",
    2048: "#edc22e",
}

FONT = ("Verdana", 24, "bold")

class Game2048UI(tk.Frame):
    def __init__(self, master, game):
        super().__init__(master)
        self.master = master
        self.game = game
        self.grid()
        self.master.title("2048 Game")
        self.master.resizable(False, False)
        self.cells = []
        self.score_label = tk.Label(self, text=f"Score: {self.game.score}", font=("Verdana", 16, "bold"), bg="#bbada0", fg="#f9f6f2")
        self.score_label.grid(row=0, column=0, columnspan=4, pady=(10, 0))
        self.init_grid()
        self.update_grid()
        self.master.bind("<Key>", self.key_handler)

    def init_grid(self):
        background = tk.Frame(self, bg="#bbada0", bd=3, width=400, height=400)
        background.grid(row=1, column=0, columnspan=4)
        for i in range(4):
            row = []
            for j in range(4):
                cell = tk.Frame(
                    background,
                    bg=TILE_COLORS[0],
                    width=100,
                    height=100
                )
                cell.grid(row=i, column=j, padx=5, pady=5)
                label = tk.Label(
                    master=cell,
                    text="",
                    bg=TILE_COLORS[0],
                    justify=tk.CENTER,
                    font=FONT,
                    width=4,
                    height=2
                )
                label.grid()
                row.append(label)
            self.cells.append(row)

    def update_grid(self):
        for i in range(4):
            for j in range(4):
                value = self.game.board[i][j]
                color = TILE_COLORS.get(value, "#ffcc00")
                self.cells[i][j].configure(
                    text=str(value) if value != 0 else "",
                    bg=color
                )
        self.score_label.config(text=f"Score: {self.game.score}")

    def key_handler(self, event):
        key = event.keysym
        if key in ("Up", "Down", "Left", "Right"):
            moved = self.game.move(key.lower())
            if moved:
                self.update_grid()
                if self.game.is_game_over():
                    messagebox.showinfo("Game Over", f"No more moves!\nFinal Score: {self.game.score}")
                    self.master.destroy()

def main():
    from game.logic import Game2048  # Make sure this path matches your logic file

    root = tk.Tk()
    game = Game2048()
    app = Game2048UI(root, game)
    app.mainloop()