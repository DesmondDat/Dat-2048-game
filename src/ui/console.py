from game.board import Board

def main():
    board = Board()
    moves = {
        'w': board.move_up,
        'a': board.move_left,
        's': board.move_down,
        'd': board.move_right
    }

    print("Welcome to 2048! Use W/A/S/D to move. Q to quit.\n")
    board.display()

    while True:
        move = input("Your move (W/A/S/D): ").lower()
        if move == 'q':
            print("Thanks for playing!")
            break
        if move in moves:
            moved = moves[move]()
            if moved:
                board.display()
            else:
                print("Move not possible. Try another direction.")
        else:
            print("Invalid input. Use W/A/S/D to move, Q to quit.")

if __name__ == "__main__":
    main()