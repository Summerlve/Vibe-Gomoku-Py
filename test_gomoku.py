#!/usr/bin/env python3
"""Test cases for Gomoku (Five in a Row) Game"""

import sys
sys.path.insert(0, '.')
from gomoku import Gomoku


def test_init():
    """Test board initialization"""
    g = Gomoku()
    assert g.size == 15
    assert g.current_player == 1
    assert len(g.board) == 15
    assert all(len(row) == 15 for row in g.board)
    assert all(all(cell == 0 for cell in row) for row in g.board)
    print("✓ test_init passed")


def test_invalid_moves_excluded():
    """Test parse_input ignores out-of-bounds coordinates"""
    g = Gomoku()
    row, col = g.parse_input("Z16")
    assert row is None and col is None
    row, col = g.parse_input("P1")
    assert row is None and col is None
    print("✓ test_invalid_moves_excluded passed")


def test_is_valid_move():
    """Test valid/invalid move detection"""
    g = Gomoku()
    assert g.is_valid_move(0, 0) == True
    assert g.is_valid_move(7, 7) == True
    assert g.is_valid_move(14, 14) == True
    assert g.is_valid_move(-1, 0) == False
    assert g.is_valid_move(0, -1) == False
    assert g.is_valid_move(15, 0) == False
    assert g.is_valid_move(0, 15) == False
    g.place_stone(0, 0)
    assert g.is_valid_move(0, 0) == False
    print("✓ test_is_valid_move passed")


def test_place_stone():
    """Test placing stones on the board"""
    g = Gomoku()
    assert g.place_stone(0, 0) == True
    assert g.board[0][0] == 1
    g.switch_player()
    assert g.place_stone(0, 1) == True
    assert g.current_player == 2
    assert g.board[0][1] == 2
    g.switch_player()
    assert g.place_stone(0, 1) == False
    print("✓ test_place_stone passed")


def test_parse_input():
    """Test coordinate parsing"""
    g = Gomoku()
    row, col = g.parse_input("A1")
    assert row == 0 and col == 0
    row, col = g.parse_input("H8")
    assert row == 7 and col == 7
    row, col = g.parse_input("o15")
    assert row == 14 and col == 14
    row, col = g.parse_input("Z16")
    assert row is None and col is None
    row, col = g.parse_input("AB")
    assert row is None and col is None
    row, col = g.parse_input("1A")
    assert row is None and col is None
    print("✓ test_parse_input passed")


def test_check_win_horizontal():
    """Test horizontal win detection"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(7, i)
    assert g.check_win(7, 4, 1) == True
    print("✓ test_check_win_horizontal passed")


def test_check_win_vertical():
    """Test vertical win detection"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(i, 7)
    assert g.check_win(4, 7, 1) == True
    print("✓ test_check_win_vertical passed")


def test_check_win_diagonal():
    """Test diagonal win detection"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(i, i)
    assert g.check_win(4, 4, 1) == True
    g2 = Gomoku()
    for i in range(5):
        g2.place_stone(i, 4 - i)
    assert g2.check_win(4, 0, 1) == True
    print("✓ test_check_win_diagonal passed")


def test_check_win_not_win():
    """Test non-winning positions"""
    g = Gomoku()
    for i in range(4):
        g.place_stone(7, i)
    assert g.check_win(7, 3, 1) == False
    g2 = Gomoku()
    g2.place_stone(0, 0)
    g2.place_stone(2, 2)
    g2.place_stone(4, 4)
    g2.place_stone(5, 6)
    assert g2.check_win(5, 6, 1) == False
    print("✓ test_check_win_not_win passed")


def test_is_full():
    """Test board full detection"""
    g = Gomoku()
    assert g.is_full() == False
    for i in range(15):
        for j in range(15):
            g.board[i][j] = 1
    assert g.is_full() == True
    for i in range(15):
        for j in range(15):
            g.board[i][j] = 0
    g.board[0][0] = 1
    assert g.is_full() == False
    print("✓ test_is_full passed")


def test_switch_player():
    """Test player switching"""
    g = Gomoku()
    assert g.current_player == 1
    g.switch_player()
    assert g.current_player == 2
    g.switch_player()
    assert g.current_player == 1
    print("✓ test_switch_player passed")


def test_win_at_boundaries():
    """Test win detection at board edges"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(0, i)
    assert g.check_win(0, 4, 1) == True
    g2 = Gomoku()
    for i in range(5):
        g2.place_stone(i, 0)
    assert g2.check_win(4, 0, 1) == True
    g3 = Gomoku()
    for i in range(5):
        g3.place_stone(i, i)
    assert g3.check_win(4, 4, 1) == True
    print("✓ test_win_at_boundaries passed")


def test_move_history():
    """Test move history tracking"""
    g = Gomoku()
    assert len(g.move_history) == 0
    g.place_stone(0, 0)
    assert len(g.move_history) == 1
    assert g.move_history[0] == (0, 0, 1)
    g.switch_player()
    g.place_stone(1, 1)
    assert len(g.move_history) == 2
    assert g.move_history[1] == (1, 1, 2)
    print("✓ test_move_history passed")


def test_parse_input_edge_cases():
    """Test extra coordinate parsing cases"""
    g = Gomoku()
    row, col = g.parse_input("h8")
    assert row == 7 and col == 7
    row, col = g.parse_input("A")
    assert row is None and col is None
    print("✓ test_parse_input_edge_cases passed")


def test_comprehensive_moves():
    """Comprehensive move validation test"""
    g = Gomoku()
    assert g.is_valid_move(0, 0) == True
    assert g.is_valid_move(14, 0) == True
    assert g.is_valid_move(0, 14) == True
    assert g.is_valid_move(14, 14) == True
    assert g.is_valid_move(7, 0) == True
    assert g.is_valid_move(7, 14) == True
    assert g.is_valid_move(0, 7) == True
    assert g.is_valid_move(14, 7) == True
    assert g.is_valid_move(-1, 7) == False
    assert g.is_valid_move(15, 7) == False
    print("✓ test_comprehensive_moves passed")


def test_sequence_play():
    """Test alternating player sequence"""
    g = Gomoku()
    for i in range(10):
        if i % 2 == 0:
            assert g.current_player == 1
        else:
            assert g.current_player == 2
        g.place_stone(i % 15, i // 3 % 15)
        g.switch_player()
    assert g.current_player == 1
    print("✓ test_sequence_play passed")


def test_ai_evaluation():
     """Test AI position evaluation"""
     g = Gomoku()
     score = g.evaluate_position(7, 7, 1)
     assert isinstance(score, int)
     assert score >= 0
     invalid = g.evaluate_position(20, 20, 1)
     assert invalid < 0
     g.place_stone(0, 0)
     occupied = g.evaluate_position(0, 0, 1)
     assert occupied < 0
     print("✓ test_ai_evaluation passed")


def test_heuristic_scoring():
    """Test heuristic scoring for different patterns"""
    g = Gomoku()
    g.place_stone(7, 7)
    score1 = g.evaluate_position(8, 8, 1)
    g.place_stone(8, 8)
    score2 = g.evaluate_position(9, 9, 1)
    assert score2 >= 0
    print("✓ test_heuristic_scoring passed")


def test_nearby_empty_moves():
    """Test nearby empty move extraction"""
    g = Gomoku()
    g.place_stone(7, 7)
    nearby = g.get_nearby_empty(7, 7, 2)
    assert isinstance(nearby, list)
    assert len(nearby) > 0
    assert (7, 7) not in nearby
    print("✓ test_nearby_empty_moves passed")


def test_immediate_win_detection():
    """Test immediate win/block move detection"""
    g = Gomoku()
    for i in range(4):
        g.place_stone(7, i)
    win = g.check_immediate_win(1)
    assert win is not None
    assert win[0] == 7
    assert win[1] == 4
    print("✓ test_immediate_win_detection passed")


def test_ai_move_selection():
    """Test AI find_best_move functionality"""
    g = Gomoku()
    move = g.find_best_move()
    assert move is not None
    assert move == (7, 7)
    g.place_stone(7, 7)
    g.switch_player()
    move = g.find_best_move()
    assert move is not None
    print("✓ test_ai_move_selection passed")


def test_empty_board_input():
    """Test empty board handling"""
    g = Gomoku()
    assert g.is_full() == False
    assert len(g.move_history) == 0
    print("✓ test_empty_board_input passed")


def test_full_diagonal_wins():
    """Test full diagonal win patterns"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(i, i)
    assert g.check_win(4, 4, 1) == True
    g2 = Gomoku()
    for i in range(5):
        g2.place_stone(i, 4 - i)
    assert g2.check_win(0, 4, 1) == True
    print("✓ test_full_diagonal_wins passed")


def test_win_edge_cases():
    """Test win detection at exact board edges"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(0, i)
    assert g.check_win(0, 4, 1) == True
    g2 = Gomoku()
    for i in range(5):
        g2.place_stone(14, i)
    assert g2.check_win(14, 4, 1) == True
    print("✓ test_win_edge_cases passed")


def test_count_consecutive_stones():
     """Test counting consecutive stones"""
     g = Gomoku()
     for i in range(5):
         g.place_stone(7, i)
     count = g.count_consecutive(7, 0, 0, 1, 1)
     assert count == 5
     count = g.count_consecutive(7, 2, 0, 1, 1)
     assert count == 3
     print("✓ test_count_consecutive_stones passed")


def test_count_opens():
    """Test counting open ends"""
    g = Gomoku()
    g.place_stone(7, 2)
    g.place_stone(7, 3)
    g.place_stone(7, 4)
    count = g.count_opens(7, 3, 0, 1)
    assert count == 2
    print("✓ test_count_opens passed")


def test_boundary_coordinates():
    """Test boundary coordinate handling"""
    g = Gomoku()
    assert g.is_valid_move(0, 0) == True
    assert g.is_valid_move(0, 14) == True
    assert g.is_valid_move(14, 0) == True
    assert g.is_valid_move(14, 14) == True
    assert g.is_valid_move(-1, 0) == False
    assert g.is_valid_move(0, -1) == False
    assert g.is_valid_move(15, 0) == False
    assert g.is_valid_move(0, 15) == False
    print("✓ test_boundary_coordinates passed")


def test_single_move_parse():
    """Test single digit parsing"""
    g = Gomoku()
    row, col = g.parse_input("A1")
    assert row == 0 and col == 0
    row, col = g.parse_input("O15")
    assert row == 14 and col == 14
    print("✓ test_single_move_parse passed")


def test_move_blocking():
     """Test move blocking scenarios"""
     g = Gomoku()
     for i in range(4):
         g.place_stone(7, i)
     g.switch_player()
     block = g.check_immediate_win(1)
     assert block is not None
     assert block[0] == 7
     assert block[1] == 4
     print("✓ test_move_blocking passed")


def test_evaluation_range():
    """Test evaluation scoring range"""
    g = Gomoku()
    score = g.evaluate_position(7, 7, 1)
    assert score >= 0
    print("✓ test_evaluation_range passed")


def test_multiple_players_swap():
    """Test multiple player swaps"""
    g = Gomoku()
    for _ in range(6):
        g.switch_player()
    assert g.current_player == 1
    print("✓ test_multiple_players_swap passed")


def test_parse_whitespace():
    """Test input with whitespace"""
    g = Gomoku()
    row, col = g.parse_input("  A1     ")
    assert row == 0 and col == 0
    row, col = g.parse_input(" h8 ")
    assert row == 7 and col == 7
    print("✓ test_parse_whitespace passed")


def test_partial_line_not_win():
    """Test that partial lines don't win"""
    g = Gomoku()
    for i in range(3):
        g.place_stone(7, i)
    assert g.check_win(7, 2, 1) == False
    for i in range(4):
        g.place_stone(0, i)
    assert g.check_win(0, 3, 1) == False
    print("✓ test_partial_line_not_win passed")


def test_get_moves_nearby():
    """Test get_moves_nearby extraction"""
    g = Gomoku()
    g.place_stone(7, 7)
    moves = g.get_moves_nearby()
    assert isinstance(moves, list)
    assert len(moves) > 0
    print("✓ test_get_moves_nearby passed")


def test_direction_vectors():
     """Test direction vector processing"""
     g = Gomoku()
     g.place_stone(6, 6)
     g.place_stone(7, 7)
     g.place_stone(8, 8)
     count = g.count_consecutive(6, 6, 1, 1, 1)
     assert count == 3
     print("✓ test_direction_vectors passed")


def test_empty_input():
    """Test empty or invalid input handling"""
    g = Gomoku()
    row, col = g.parse_input("")
    assert row is None and col is None
    row, col = g.parse_input("A")
    assert row is None and col is None
    row, col = g.parse_input("1")
    assert row is None and col is None
    print("✓ test_empty_input passed")


def test_large_coordinates():
    """Test large coordinate values"""
    g = Gomoku()
    row, col = g.parse_input("O15")
    assert row == 14 and col == 14
    row, col = g.parse_input("A1")
    assert row == 0 and col == 0
    print("✓ test_large_coordinates passed")


def test_minimax_evaluation():
    """Test minimax AI evaluation"""
    g = Gomoku()
    g.place_stone(7, 7)
    g.switch_player()
    move = g.find_best_move()
    assert move is not None
    assert isinstance(move, tuple)
    assert len(move) == 2
    print("✓ test_minimax_evaluation passed")


def test_board_state_preservation():
    """Test that board state is properly preserved"""
    g = Gomoku()
    g.place_stone(0, 0)
    g.switch_player()
    g.place_stone(1, 1)
    assert g.board[0][0] == 1
    assert g.board[1][1] == 2
    print("✓ test_board_state_preservation passed")


def test_all_win_directions():
    """Test all win directions including complex patterns"""
    g = Gomoku()
    for i in range(5):
        g.place_stone(5, i)
    assert g.check_win(5, 4, 1) == True
    g2 = Gomoku()
    for i in range(5):
        g2.place_stone(i, 5)
    assert g2.check_win(4, 5, 1) == True
    g3 = Gomoku()
    for i in range(5):
        g3.place_stone(i, i)
    assert g3.check_win(4, 4, 1) == True
    g4 = Gomoku()
    for i in range(5):
        g4.place_stone(i, 4 - i)
    assert g4.check_win(4, 0, 1) == True
    print("✓ test_all_win_directions passed")


def test_complex_chess_patterns():
    """Test complex chess-like patterns on board"""
    g = Gomoku()
    g.place_stone(7, 7)
    g.place_stone(6, 6)
    g.place_stone(8, 8)
    g.place_stone(5, 5)
    g.place_stone(9, 9)
    assert g.check_win(9, 9, 1) == True
    print("✓ test_complex_chess_patterns passed")


def test_nearby_evaluation():
    """Test nearby move evaluation efficiency"""
    g = Gomoku()
    g.place_stone(7, 7)
    g.place_stone(6, 6)
    nearby = g.get_nearby_empty(7, 7, 2)
    assert len(nearby) < 225
    print("✓ test_nearby_evaluation passed")


def test_win_score_boundary():
    """Test win score at boundary values"""
    g = Gomoku()
    g.place_stone(7, 7)
    score1 = g.evaluate_position(7, 6, 1)
    score2 = g.evaluate_position(7, 8, 1)
    assert isinstance(score1, int)
    assert isinstance(score2, int)
    print("✓ test_win_score_boundary passed")


def run_all_tests():
    """Run all test cases"""
    print("=" * 50)
    print("Running Gomoku Test Cases")
    print("=" * 50)
    print()
    
    try:
        test_init()
        test_is_valid_move()
        test_place_stone()
        test_parse_input()
        test_check_win_horizontal()
        test_check_win_vertical()
        test_check_win_diagonal()
        test_check_win_not_win()
        test_is_full()
        test_switch_player()
        test_win_at_boundaries()
        test_move_history()
        test_invalid_moves_excluded()
        test_parse_input_edge_cases()
        test_comprehensive_moves()
        test_sequence_play()
        test_ai_evaluation()
        test_heuristic_scoring()
        test_nearby_empty_moves()
        test_immediate_win_detection()
        test_ai_move_selection()
        test_empty_board_input()
        test_full_diagonal_wins()
        test_win_edge_cases()
        test_count_consecutive_stones()
        test_count_opens()
        test_boundary_coordinates()
        test_single_move_parse()
        test_move_blocking()
        test_evaluation_range()
        test_multiple_players_swap()
        test_parse_whitespace()
        test_partial_line_not_win()
        test_get_moves_nearby()
        test_direction_vectors()
        test_empty_input()
        test_large_coordinates()
        test_minimax_evaluation()
        test_board_state_preservation()
        test_all_win_directions()
        test_complex_chess_patterns()
        test_nearby_evaluation()
        test_win_score_boundary()
        
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Test error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print()
    print("=" * 50)
    print("All tests passed!")
    print("=" * 50)
    return True


if __name__ == "__main__":
    run_all_tests()
