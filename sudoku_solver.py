"""
Sudoku Solver using Backtracking
Compares a basic solver (first empty cell) with an optimized one
(MRV heuristic: pick the empty cell with the fewest candidates).
"""
import time

# 0 = empty cell
EASY = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9],
]

# A well-known hard puzzle (few clues, punishes naive search)
HARD = [
    [0,0,0,0,0,0,0,1,2],
    [0,0,0,0,3,5,0,0,0],
    [0,0,0,6,0,0,0,7,0],
    [7,0,0,0,0,0,3,0,0],
    [0,0,0,4,0,0,8,0,0],
    [1,0,0,0,0,0,0,0,0],
    [0,0,0,1,2,0,0,0,0],
    [0,8,0,0,0,0,0,4,0],
    [0,5,0,0,0,0,6,0,0],
]

def print_board(b):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("------+-------+------")
        row = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row += "| "
            row += (str(b[r][c]) if b[r][c] else ".") + " "
        print(row)

def is_valid(b, r, c, n):
    """Can digit n be placed at (r, c)?"""
    if n in b[r]:
        return False
    if any(b[i][c] == n for i in range(9)):
        return False
    br, bc = 3 * (r // 3), 3 * (c // 3)
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if b[i][j] == n:
                return False
    return True

def candidates(b, r, c):
    return [n for n in range(1, 10) if is_valid(b, r, c, n)]

# ---------- Version 1: basic backtracking ----------
def solve_basic(b, stats):
    stats["calls"] += 1
    for r in range(9):
        for c in range(9):
            if b[r][c] == 0:
                for n in range(1, 10):
                    if is_valid(b, r, c, n):
                        b[r][c] = n
                        if solve_basic(b, stats):
                            return True
                        b[r][c] = 0      # backtrack
                return False
    return True                           # no empty cells left

# ---------- Version 2: backtracking + MRV heuristic ----------
def solve_mrv(b, stats):
    stats["calls"] += 1
    best, best_cands = None, None
    for r in range(9):
        for c in range(9):
            if b[r][c] == 0:
                cands = candidates(b, r, c)
                if not cands:
                    return False          # dead end, prune immediately
                if best is None or len(cands) < len(best_cands):
                    best, best_cands = (r, c), cands
    if best is None:
        return True
    r, c = best
    for n in best_cands:
        b[r][c] = n
        if solve_mrv(b, stats):
            return True
        b[r][c] = 0
    return False

def run(name, puzzle, solver):
    board = [row[:] for row in puzzle]
    stats = {"calls": 0}
    t = time.perf_counter()
    ok = solver(board, stats)
    dt = time.perf_counter() - t
    print(f"{name}: solved={ok}, recursive calls={stats['calls']:,}, time={dt:.4f}s")
    return board, stats["calls"], dt

if __name__ == "__main__":
    print("Easy puzzle (unsolved):")
    print_board(EASY)
    solved, *_ = run("Basic  / Easy", EASY, solve_basic)
    print("\nEasy puzzle (solved):")
    print_board(solved)
    print()
    run("MRV    / Easy", EASY, solve_mrv)
    run("MRV    / Hard", HARD, solve_mrv)
    print("\n(Running basic solver on HARD puzzle; this may take a while...)")
    run("Basic  / Hard", HARD, solve_basic)