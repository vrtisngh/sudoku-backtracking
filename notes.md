# Backtracking Notes: Sudoku Solver

## What is backtracking?
Backtracking solves a problem by building a solution one step at a time.
If a step leads to a dead end, I undo it and try something else.
It is like walking through a maze: at each fork I pick a path, and if it
is blocked I go back to the last fork and take a different path.

## How it works on Sudoku
1. Find an empty cell.
2. Try the digits 1 to 9 in that cell.
3. For each digit, check the rules (row, column, 3x3 box).
4. If the digit is legal, place it and move on to the next empty cell
   (this is the recursive call).
5. If no digit works in a later cell, return False. The previous cell
   resets to 0 (the backtrack) and tries its next digit.
6. When there are no empty cells left, the puzzle is solved.

## Key parts of my code
- `is_valid`: checks that a digit is not already in the row, column,
  or 3x3 box.
- `solve_basic`: finds the first empty cell and tries digits 1 to 9.
- `b[r][c] = 0`: this line undoes a wrong guess. Without it, wrong
  digits stay on the board and the solver breaks.
- `solve_mrv`: picks the empty cell with the fewest legal digits first.

## Why MRV helps
Cells with only 1 or 2 legal digits are the most constrained, so
filling them first reveals dead ends early. If any empty cell has zero
candidates, the solver stops that branch right away instead of
exploring it.

## Why the hard puzzle is slow
The hard puzzle has few starting clues, so there are many more choices
to explore. The basic solver wastes millions of calls on branches that
could have been rejected early.

