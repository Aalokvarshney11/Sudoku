from solved import solver
from Puzzle import generate_puzzle 

""" board = [
   c   0 1 2    3 4 5    6 7 8
   ro [5,3,0, | 0,7,0 | ,0,0,0],
   r1 [6,0,0, | 1,9,5 | ,0,0,0],
   r2 [0,9,8, | 0,0,0 | ,0,6,0],
    _  _  _  _  _  _  _  _  _  _

   r3 [8,0,0, | 0,6,0 | ,0,0,3],
   r4 [4,0,0, | 8,0,3 | ,0,0,1],
   r5 [7,0,0, | 0,2,0 | ,0,0,6],
    _  _  _  _  _  _  _  _  _  _

   r6 [0,6,0, | 0,0,0 | ,2,8,0],
   r7 [0,0,0, | 4,1,9 | ,0,0,5],
   r8 [0,0,0, | 0,8,0 | ,0,7,9]
]"""
from Puzzle import generate_puzzle

board = []
puzzle, solution = generate_puzzle(40)
board.extend(puzzle)


for i in range(9):
    if i % 3 == 0 and i != 0:
        print("-" * 21)

    for j in range(9):
        if j % 3 == 0 and j != 0:
            print("|", end=" ")

        print(board[i][j], end=" ")

    print()
print(" ")
sol = input(" you want solution :   yes? ")

if sol == "yes" :
    print("\n====  MAIN RESULT ==== \n")
    if solver(board):
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("-" * 21)

            for j in range(9):
                if j % 3 == 0 and j != 0:
                    print("|", end=" ")

                print(board[i][j], end=" ")

            print()
        print(" ")
    else:
        print("No solution exists")

