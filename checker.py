
def check_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return (row, col)
    return None

def check_row(board , num  , row ):    
    for col in range(9):
        if board[row][col] == num:
            return False
            
    return True

def check_col(board , num  , col):
    for row in range (9):
            if board[row][col] == num :
                return False
    return True

def check_box(board , row , col , num ):
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == num:
                return False
    return True

def is_vaild(board , row , col , num ):
    checkbox = check_box(board , row , col , num)
    checkrow = check_row( board , num , row )
    checkcol = check_col(board , num , col)
    if checkbox == True and checkrow == True and checkcol == True :
        return True
    return False


def num_checker(board , row , col ):
    for num in range (1 , 10):
        vaild = is_vaild(board , row , col , num )
        if vaild == True :
            print (num)
            print (True)
        else:
            print (num)
            print(False)

#num_checker(board , row , col)


 
