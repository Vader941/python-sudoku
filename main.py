# main.py

from board import Board

def print_welcome():
    print("Welcome to Sudoku!")
    print("Type 'quit' at any time to exit.")
    print("Use the format: row col number (e.g., A 5 9) to place a number.")

def get_user_input():
    raw = input("Your move (e.g., A 5 9): ").strip()
    if raw.lower() == 'quit':
        return None
    parts = raw.split()
    if len(parts) != 3:
        print("Invalid input format. Enter: letter number number (e.g., A 5 9).")
        return get_user_input()
    row = parts[0]
    if len(row) != 1 or not row.isalpha():
        print("Row must be a single letter A-I.")
        return get_user_input()
    try:
        c = int(parts[1])
        val = int(parts[2])
        return (row, c, val)
    except ValueError:
        print("Column and value must be numbers (1-9).")
        return get_user_input()

def main():
    print_welcome()
    
    # Load board with a placeholder puzzle (you’ll load from file soon)
    puzzle = [
        [0, 0, 0, 2, 6, 0, 7, 0, 1],
        [6, 8, 0, 0, 7, 0, 0, 9, 0],
        [1, 9, 0, 0, 0, 4, 5, 0, 0],
        [8, 2, 0, 1, 0, 0, 0, 4, 0],
        [0, 0, 4, 6, 0, 2, 9, 0, 0],
        [0, 5, 0, 0, 0, 3, 0, 2, 8],
        [0, 0, 9, 3, 0, 0, 0, 7, 4],
        [0, 4, 0, 0, 5, 0, 0, 3, 6],
        [7, 0, 3, 0, 1, 8, 0, 0, 0]
    ]

    board = Board(puzzle)

    while not board.is_complete():
        board.display()
        move = get_user_input()
        if move is None:
            print("Goodbye!")
            break
        row, col, num = move
        # Pass inputs directly; Board handles translation (letter row, 1-based column)
        if not board.place_number(row, col, num):
            print("Invalid move! Try again.")

    if board.is_complete():
        print("Congratulations! You've completed the puzzle.")

if __name__ == "__main__":
    main()
