# board.py

from colorama import init, Fore, Style
init(autoreset=True)

class Board:
    def __init__(self, puzzle):
        self.grid = [row[:] for row in puzzle]  # make a copy
        self.original = [[cell != 0 for cell in row] for row in puzzle]
        self.rows = "ABCDEFGHI"
        self.row_map = {letter: idx for idx, letter in enumerate(self.rows)}

    def display(self):
        """
        Display the Sudoku board with proper formatting and color coding.
        Colors: Cyan = original puzzle numbers, Green = valid user entries, Red = invalid entries
        """
        # Print column headers (1-9) with proper spacing
        print("    1 2 3   4 5 6   7 8 9")
        # Print top border of the grid (7 dashes per 3x3 box)
        print("  +-------+-------+-------+")
        
        for i, row in enumerate(self.grid):
            # Row label and left border
            line = chr(65 + i) + " |"
            for j, _ in enumerate(row):
                val = self.grid[i][j]
                # Fixed-width token: 2 columns per cell (leading space + digit), or two spaces if empty
                if val == 0:
                    token = "  "
                elif self.original[i][j]:
                    token = " " + Fore.CYAN + str(val)
                else:
                    if self.is_valid_move(i, j, val):
                        token = " " + Fore.GREEN + str(val)
                    else:
                        token = " " + Fore.RED + str(val)
                line += token

                # After each 3rd column, add one padding space, then the box separator
                if (j + 1) % 3 == 0:
                    line += " |"  # pad to 7 chars per box (2+2+2+1) then border
            print(line)

            # After each 3rd row, draw a horizontal box separator (7 dashes per box)
            if (i + 1) % 3 == 0:
                print("  +-------+-------+-------+")
    def translate_input(self, row_letter, col_number):
        #Convert leter to index
        row = self.row_map.get(row_letter.upper())
        col = int(col_number) -1
        return row, col
    
    def place_number(self, row, col, value):
        #translate the row and column to index id
        row_idx, col_idx = self.translate_input(row, col)
        
        """
        Place a number on the board at the specified position.
        Only allows placement in cells that weren't part of the original puzzle.
        """
        # Only allow placement if the cell is not original
        if self.original[row_idx][col_idx]:
            print("You cannot overwrite original puzzle cells.")
            return False

        self.grid[row_idx][col_idx] = value
        return True

    def is_valid_move(self, row, col, value):
        
        """
        Check if placing a value at the given position follows Sudoku rules.
        Sudoku rules: each number 1-9 must appear exactly once in each row, column, and 3x3 box.
        """
        # Rule 1: Check if the value already exists in the same row
        # We loop through all columns in the current row
        for j in range(9):
            # If we find the same value in this row (but not in the same cell we're checking)
            if self.grid[row][j] == value and j != col:
                return False  # This would be a duplicate in the row, so invalid

        # Rule 2: Check if the value already exists in the same column
        # We loop through all rows in the current column
        for i in range(9):
            # If we find the same value in this column (but not in the same cell we're checking)
            if self.grid[i][col] == value and i != row:
                return False  # This would be a duplicate in the column, so invalid

        # Rule 3: Check if the value already exists in the same 3x3 box
        # First, find which 3x3 box this cell belongs to
        # Sudoku has 9 boxes arranged in a 3x3 grid of boxes
        box_row = (row // 3) * 3  # Top-left row of the 3x3 box (0, 3, or 6)
        box_col = (col // 3) * 3  # Top-left column of the 3x3 box (0, 3, or 6)
        
        # Check all cells in this 3x3 box
        for i in range(box_row, box_row + 3):  # 3 rows in the box
            for j in range(box_col, box_col + 3):  # 3 columns in the box
                # If we find the same value in this box (but not in the same cell we're checking)
                if self.grid[i][j] == value and (i != row or j != col):
                    return False  # This would be a duplicate in the box, so invalid

        # If we made it here, the value doesn't violate any rules
        return True
    
    def clear_cell(self, row, col):
        row_idx, col_idx = self.translate_input(row, col)
        """
        Clear a cell by setting its value to 0 (empty).
        Only allows clearing cells that weren't part of the original puzzle.
        """
        # Check if this cell contains an original puzzle number
        if self.original[row_idx][col_idx]:
            print("You cannot clear an original puzzle cell.")
            return False
        
        # Set the cell to 0 (empty)
        self.grid[row_idx][col_idx] = 0
        return True

    def is_complete(self):
        """
        Check if the entire Sudoku puzzle is solved correctly.
        A puzzle is complete when:
        1. All cells are filled (no zeros)
        2. All values follow Sudoku rules
        """
        # Check every single cell in the 9x9 grid
        for i in range(9):  # Loop through all rows
            for j in range(9):  # Loop through all columns
                val = self.grid[i][j]
                
                # Check if this cell is empty (represented by 0)
                if val == 0:
                    return False  # Puzzle not complete - has empty cells
                
                # Check if this cell's value violates Sudoku rules
                # We temporarily check if placing this value here would be valid
                if not self.is_valid_move(i, j, val):
                    return False  # Puzzle has rule violations
        
        # If we checked all cells and found no empty cells or rule violations
        return True
