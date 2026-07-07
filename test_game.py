from main import is_column_full, is_board_full, fill_board_spot, attack, score_calculator

def test_is_column_full_when_full():
    board = [[1,0,0],[1,0,0],[1,0,0]]
    result = is_column_full(board, column=0)
    assert result == True

def test_is_column_full_when_not_full():
    board = [[1,0,0],[1,0,0],[1,0,0]]
    result = is_column_full(board, column=1)
    assert result == False

def test_is_board_full_when_full():
    board = [[2,2,2],[3,4,3],[5,1,6]]
    result = is_board_full(board)
    assert result == True

def test_is_board_full_when_not_full():
    board = [[1,2,0],[3,3,3],[0,0,0]]
    result = is_board_full(board)
    assert result == False

def test_fill_board_spot():
    board = [[1,1,0],[2,1,2],[5,5,4]]
    fill_board_spot(board, column=2, value=3)
    assert board[0][2] == 3

def test_attack():
    board = [[6,1,0],[6,1,2],[6,5,0]]
    attack(board, column=0, value=6)
    assert [row[0] for row in board] == [0,0,0]

def test_score_calculator():
    player = {'player': 1, 'board': [[6,1,0],[6,1,2],[6,5,0]]}
    result = score_calculator(player)
    assert result == 65
