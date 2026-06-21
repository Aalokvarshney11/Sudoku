from checker import check_empty, is_vaild

def solver(board):
    empty = check_empty(board)

    if empty is None:
        return True

    row, col = empty

    for num in range(1, 10):

        if is_vaild(board, row, col, num):

            board[row][col] = num

            if solver(board):
                return True

            board[row][col] = 0

    return False