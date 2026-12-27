"""Test cases for tictactoe.py  (run:  python test_tictactoe.py)"""
import unittest
import tictactoe as t


def scripted(inputs):
    it = iter(inputs)
    return lambda prompt="": next(it)


def b(s):
    """Build a board from a 9-char string, using '.' for empty cells."""
    return [c if c != "." else " " for c in s]


class TestTicTacToe(unittest.TestCase):

    def test_1_empty_board_at_start(self):
        board = t.new_board()
        self.assertEqual(board, [" "] * 9)
        self.assertEqual(len(t.legal_moves(board)), 9)
        self.assertIsNone(t.get_winner(board))
        self.assertFalse(t.is_terminal(board))

    def test_2_occupied_cell_rejected(self):
        board = b("X........")
        msgs = []
        move = t.get_human_move(board, scripted(["1", "5"]), msgs.append)
        self.assertEqual(move, 4)
        self.assertIn("already taken", msgs[0])
        with self.assertRaises(ValueError):
            t.make_move(board, 0, "O")

    def test_3_invalid_inputs_handled(self):
        board = t.new_board()
        msgs = []
        inputs = scripted(["abc", "0", "10", "", "3"])
        move = t.get_human_move(board, inputs, msgs.append)
        self.assertEqual(move, 2)
        self.assertEqual(len(msgs), 4)

    def test_4_human_wins_game_stops(self):
        out = []
        # X (human) to move with X on 1,2 ; plays 3 to complete the row.
        # Only ONE input is supplied: if the game did not stop, it fails.
        result = t.play_game(True, scripted(["3"]), out.append,
                             b("XX.OO...."))
        self.assertEqual(result, "X")
        self.assertIn("You win!", out)

    def test_5_draw_detected(self):
        board = b("XOXXOOOXX")
        self.assertIsNone(t.get_winner(board))
        self.assertTrue(t.is_draw(board))
        self.assertTrue(t.is_terminal(board))
        out = []
        result = t.play_game(True, scripted(["9"]), out.append,
                             b("XOXXOOOX."))
        self.assertEqual(result, "draw")
        self.assertIn("It's a draw!", out)

    def test_6_ai_takes_immediate_win(self):
        board = b("OO.XX....")      # AI (O) can win at cell index 2
        self.assertEqual(t.best_move(board), 2)

    def test_7_ai_blocks_opponent(self):
        board = b("XX..O....")      # Human (X) threatens index 2
        self.assertEqual(t.best_move(board), 2)

    def test_8_ai_never_loses_exhaustive(self):
        """Human tries EVERY possible move sequence; AI must never lose."""
        def explore(board, human_turn):
            if t.is_terminal(board):
                self.assertNotEqual(t.get_winner(board), t.HUMAN)
                return
            if human_turn:
                for m in t.legal_moves(board):
                    explore(t.make_move(board, m, t.HUMAN), False)
            else:
                explore(t.make_move(board, t.best_move(board), t.AI), True)
        explore(t.new_board(), True)    # human first
        first = t.best_move(t.new_board())        # AI moves first
        explore(t.make_move(t.new_board(), first, t.AI), True)

    def test_9_full_game_simulation_ends(self):
        out = []
        moves = ["1", "9", "2", "3", "4", "5", "6", "7", "8"]
        result = t.play_game(True, scripted(moves), out.append)
        self.assertIn(result, ("X", "O", "draw"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
