import random
from checker import check_empty, is_vaild


def solve(board):
    empty = check_empty(board)

    if empty is None:
        return True

    row, col = empty

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    random.shuffle(numbers)

    for num in numbers:
        if is_vaild(board, row, col, num):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False


def generate_board():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve(board)
    return board


def generate_puzzle(remove_cells=40):
    solution = generate_board()
    puzzle = [row[:] for row in solution]

    removed = 0

    while removed < remove_cells:
        row = random.randint(0, 8)
        col = random.randint(0, 8)

        if puzzle[row][col] != 0:
            puzzle[row][col] = 0
            removed += 1

    return puzzle, solution



main_borad, solution = generate_puzzle(40)

# print("Puzzle:\n")
# for row in main_borad:
#     print(*row)

# print("\nSolution:\n")
# for row in solution:
#     print(*row)