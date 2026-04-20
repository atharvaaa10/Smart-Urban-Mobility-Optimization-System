"""
N-Queens Problem — Backtracking
Returns all solutions with board representations and steps explored.
"""


def solve_n_queens(n):
    """
    Solve the N-Queens problem using backtracking.

    Args:
        n (int): size of the board (n x n), place n queens.

    Returns:
        solutions  : list of solutions, each is a list of n column positions (0-indexed)
                     e.g. [1, 3, 0, 2] means queen in row i is at column solutions[i]
        boards     : list of human-readable n×n board strings per solution
        steps      : list of step dicts recording every placement/backtrack
        total_steps: total number of recursive calls explored
    """
    solutions = []
    boards = []
    steps = []
    call_count = [0]

    # Three sets to check conflicts in O(1)
    cols = set()
    diag1 = set()   # row - col  (top-left to bottom-right diagonal)
    diag2 = set()   # row + col  (top-right to bottom-left diagonal)

    placement = []  # placement[row] = col

    def backtrack(row):
        call_count[0] += 1

        if row == n:
            solution = placement[:]
            solutions.append(solution)
            boards.append(_build_board(solution, n))
            steps.append({
                "event": "solution_found",
                "placement": solution,
                "solution_number": len(solutions)
            })
            return

        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                steps.append({
                    "event": "conflict",
                    "row": row,
                    "col": col,
                    "reason": _conflict_reason(row, col, cols, diag1, diag2)
                })
                continue

            # Place queen
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            placement.append(col)
            steps.append({
                "event": "place",
                "row": row,
                "col": col,
                "board_snapshot": _build_board(placement + [-1] * (n - len(placement)), n)
            })

            backtrack(row + 1)

            # Remove queen (backtrack)
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            placement.pop()
            steps.append({
                "event": "backtrack",
                "row": row,
                "col": col
            })

    backtrack(0)

    return solutions, boards, steps, call_count[0]


def _conflict_reason(row, col, cols, diag1, diag2):
    reasons = []
    if col in cols:
        reasons.append(f"column {col} already occupied")
    if (row - col) in diag1:
        reasons.append("diagonal (↘) conflict")
    if (row + col) in diag2:
        reasons.append("diagonal (↙) conflict")
    return "; ".join(reasons)


def _build_board(placement, n):
    """Build an n×n board from placement list. -1 means empty row."""
    board = []
    for row in range(n):
        if row < len(placement) and placement[row] >= 0:
            col = placement[row]
            line = "." * col + "Q" + "." * (n - col - 1)
        else:
            line = "." * n
        board.append(line)
    return board
