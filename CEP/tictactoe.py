"""
Tic-Tac-Toe: Human vs AI (Minimax with Alpha-Beta Pruning)
CEP Assignment - Artificial Intelligence

STATE REPRESENTATION
    The board is a list of 9 strings (indices 0..8), read row by row:
         0 | 1 | 2
        ---+---+---
         3 | 4 | 5
        ---+---+---
         6 | 7 | 8
    Each cell holds "X", "O" or " " (empty).
    The human is "X"; the AI is "O".
"""

EMPTY = " "
HUMAN = "X"
AI = "O"

# The 8 winning lines: 3 rows, 3 columns, 2 diagonals.
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

# Heuristic move ordering: centre, corners, then edges.
# Good ordering makes alpha-beta prune more branches.
MOVE_ORDER = [4, 0, 2, 6, 8, 1, 3, 5, 7]

nodes_visited = 0   # counter used in the report to show search effort



# STATE AND RULES

def new_board():
    """Return an empty 3x3 board (the initial state)."""
    return [EMPTY] * 9


def display_board(board):
    """Return the board as text. Empty cells show their number (1-9)."""
    cells = [board[i] if board[i] != EMPTY else str(i + 1)
             for i in range(9)]
    rows = []
    for r in range(3):
        rows.append(" " + " | ".join(cells[3 * r:3 * r + 3]))
    return "\n---+---+---\n".join(rows)


def legal_moves(board):
    """Actions: indices of all empty cells, in heuristic order."""
    return [i for i in MOVE_ORDER if board[i] == EMPTY]


def make_move(board, index, player):
    """Transition function: return a NEW board with the move applied.
    Raises ValueError for an illegal move (out of range or occupied)."""
    if not (0 <= index <= 8):
        raise ValueError("Cell must be between 1 and 9.")
    if board[index] != EMPTY:
        raise ValueError("Cell is already occupied.")
    new = board[:]
    new[index] = player
    return new


def get_winner(board):
    """Return "X" or "O" if that player has three in a row, else None."""
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    """Draw: board full and no winner."""
    return EMPTY not in board and get_winner(board) is None


def is_terminal(board):
    """Game over if someone has won or the board is full."""
    return get_winner(board) is not None or EMPTY not in board


# ----------------------------------------------------------------------
# AI: MINIMAX WITH ALPHA-BETA PRUNING
# ----------------------------------------------------------------------
def evaluate(board, depth):
    """Utility of a terminal state from the AI's point of view.
    Heuristic: faster wins score higher and slower losses score higher,
    so the AI wins as quickly as possible and delays defeat."""
    winner = get_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    return 0


def minimax(board, depth, maximizing, alpha, beta):
    """Return the minimax value of 'board'.
    maximizing=True  -> AI to move (picks the highest value)
    maximizing=False -> human to move (picks the lowest value)
    alpha/beta bound the values still worth exploring (pruning)."""
    global nodes_visited
    nodes_visited += 1

    if is_terminal(board):
        return evaluate(board, depth)

    if maximizing:
        best = -100
        for move in legal_moves(board):
            value = minimax(make_move(board, move, AI), depth + 1,
                            False, alpha, beta)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:      # opponent will never allow this branch
                break
        return best
    else:
        best = 100
        for move in legal_moves(board):
            value = minimax(make_move(board, move, HUMAN), depth + 1,
                            True, alpha, beta)
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best


def best_move(board):
    """Choose the AI move with the highest minimax value."""
    global nodes_visited
    nodes_visited = 0
    best_value, chosen = -100, None
    for move in legal_moves(board):
        value = minimax(make_move(board, move, AI), 1, False, -100, 100)
        if value > best_value:     # strict ">": keep first best move
            best_value, chosen = value, move
    return chosen


# ----------------------------------------------------------------------
# HUMAN INPUT AND GAME LOOP
# ----------------------------------------------------------------------
def get_human_move(board, input_fn=input, output_fn=print):
    """Ask until the human enters a legal cell number (returns 0..8)."""
    while True:
        raw = input_fn("Your move (1-9): ").strip()
        if not raw.isdigit():
            output_fn("Invalid input: enter a number from 1 to 9.")
            continue
        index = int(raw) - 1
        if not (0 <= index <= 8):
            output_fn("Invalid input: number must be from 1 to 9.")
            continue
        if board[index] != EMPTY:
            output_fn("That cell is already taken. Choose another.")
            continue
        return index


def play_game(human_first=True, input_fn=input, output_fn=print,
              board=None):
    """Run one game. Returns "X", "O" or "draw".
    'board' lets tests start from a prepared position (default: empty)."""
    board = new_board() if board is None else board
    turn = HUMAN if human_first else AI
    output_fn("You are X. The AI is O.")
    output_fn(display_board(board))

    while not is_terminal(board):
        if turn == HUMAN:
            move = get_human_move(board, input_fn, output_fn)
            board = make_move(board, move, HUMAN)
        else:
            move = best_move(board)
            board = make_move(board, move, AI)
            output_fn("AI plays cell %d." % (move + 1))
        output_fn(display_board(board))
        turn = AI if turn == HUMAN else HUMAN

    winner = get_winner(board)
    if winner == HUMAN:
        output_fn("You win!")
    elif winner == AI:
        output_fn("AI wins!")
    else:
        output_fn("It's a draw!")
    return winner if winner else "draw"


def main():
    print("=== TIC-TAC-TOE: HUMAN vs AI ===")
    while True:
        choice = input("Do you want to go first? (y/n): ").strip().lower()
        if choice in ("y", "n"):
            break
        print("Please type y or n.")
    play_game(human_first=(choice == "y"))
    print("Thanks for playing.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGame ended by user.")
