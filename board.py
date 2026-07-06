def createboard():
    board=[]
    for i in range(6):
        row=[]
        for j in range(7):
            row.append(".")
        board.append(row)
    return board
board=createboard()
def printboard(board):
    for i in range(0,7):
        print(i,end=" ")
    print()
    for row in board:
        for cell in row:
            print(cell,end=" ")
        print()
printboard(board)
def drop_piece(board,col,piece):

    for i in range(5,-1,-1):
        if board[i][col]==".":
            board[i][col]=piece 
            return  
    printboard(board)
def is_board_full(board):
    for row in board:
        for cell in row:
            if(cell=="."):
                return False
    return True

is_board_full(board)
if is_board_full(board):
    print("Game OVER!")
else:
    print("Yes, you can continue the game.")
def check_winner(board,piece):
    for r in range(0,6):
        for c in range(0,4):
            if(board[r][c]==board[r][c+1]==board[r][c+2]==board[r][c+3]==piece):
                return True 
    for r in range(0,3):
        for c in range(0,7):
            if(board[r][c]==board[r+1][c]==board[r+2][c]==board[r+3][c]==piece):
                return True
    for r in range(0,3):
        for c in range(0,4):
            if(board[r][c]==board[r+1][c+1]==board[r+2][c+2]==board[r+3][c+3]==piece):
                return True 
    for r in range(5,2,-1):
        for c in range(0,4):
            if(board[r][c]==board[r-1][c+1]==board[r-2][c+2]==board[r-3][c+3]==piece):
                return True
    return False
def ai_move(board):
    import random
    while True:
        column=random.randint(0,6)
        if board[0][column]==".":
            return column
def game_loop():
    board=createboard()
    turn=0
    while True:
        printboard(board)
        if(turn%2==0):
            column=int(input("Enter the column number:"))
            drop_piece(board,column,"X")
            if check_winner(board,"X")==True:
                printboard(board)
                print("You won!")
                break
        else:
                ai_column=ai_move(board)
                drop_piece(board,ai_column,"O")
                if check_winner(board,"O")==True:
                    printboard(board)
                    print("AI won!")
                    break
        if is_board_full(board):
            printboard(board)
            print("Game Draw!")
            break
        turn=turn+1
        
game_loop()



