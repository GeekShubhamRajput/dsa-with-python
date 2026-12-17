## Set: Valid Sudoku

# Write the is_valid_sudoku(board) function.
# Check a partly filled 9 x 9 Sudoku board. Return True if no digit repeats in any row,
# any column, or any of the nine 3 x 3 boxes. Otherwise return False.

def is_valid_sudoku(board):
  seen = set()
  for row in range(9):
    for col in range(9):
      value = board[row][col]
      if value == ".":
        continue
      box = (row // 3) * 3 + col // 3
      row_key = value + " in row " + str(row)
      col_key = value + " in col " + str(col)
      box_key = value + " in box " + str(box)
      if row_key in seen or col_key in seen or box_key in seen:
        return False
      seen.add(row_key)
      seen.add(col_key)
      seen.add(box_key)
  return True

board = [
  ["5", "3", ".", ".", "7", ".", ".", ".", "."],
  ["6", ".", ".", "1", "9", "5", ".", ".", "."],
  [".", "9", "8", ".", ".", ".", ".", "6", "."],
  ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
  ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
  ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
  [".", "6", ".", ".", ".", ".", "2", "8", "."],
  [".", ".", ".", "4", "1", "9", ".", ".", "5"],
  [".", ".", ".", ".", "8", ".", ".", "7", "9"],
]

print("Valid board:", is_valid_sudoku(board))
board[0][6] = "5"
print("Second 5 in row 0:", is_valid_sudoku(board))
board[0][6] = "."

board[0][8] = "9"
print("Second 9 in column 8:", is_valid_sudoku(board))
board[0][8] = "."

board[1][1] = "8"
print("Second 8 in the top-left box:", is_valid_sudoku(board))
board[1][1] = "."
"""
  EXPECTED OUTPUT:
  ----------------
  Valid board: True
  Second 5 in row 0: False
  Second 9 in column 8: False
  Second 8 in the top-left box: False
"""
