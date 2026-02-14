import copy
from engine import *

piece_value = {
    "p":1,"n":3,"b":3,"r":5,"q":9,"k":0
}

def evaluate(board):
    score = 0
    for row in board:
        for p in row:
            if p!="":
                val = piece_value[p.lower()]
                score += val if p.isupper() else -val
    return score

def minimax(board, depth, alpha, beta, maximizing):
    if depth==0:
        return evaluate(board), None

    turn = "white" if maximizing else "black"
    best_move = None

    if maximizing:
        max_eval = -999
        for r in range(8):
            for c in range(8):
                piece = board[r][c]
                if piece!="" and piece.isupper():
                    moves = get_legal_moves(board,r,c,turn)
                    for nr,nc in moves:
                        temp = copy.deepcopy(board)
                        temp[nr][nc]=temp[r][c]
                        temp[r][c]=""
                        eval,_ = minimax(temp,depth-1,alpha,beta,False)
                        if eval>max_eval:
                            max_eval=eval
                            best_move=(r,c,nr,nc)
                        alpha=max(alpha,eval)
                        if beta<=alpha:
                            break
        return max_eval,best_move
    else:
        min_eval = 999
        for r in range(8):
            for c in range(8):
                piece = board[r][c]
                if piece!="" and piece.islower():
                    moves = get_legal_moves(board,r,c,turn)
                    for nr,nc in moves:
                        temp = copy.deepcopy(board)
                        temp[nr][nc]=temp[r][c]
                        temp[r][c]=""
                        eval,_ = minimax(temp,depth-1,alpha,beta,True)
                        if eval<min_eval:
                            min_eval=eval
                            best_move=(r,c,nr,nc)
                        beta=min(beta,eval)
                        if beta<=alpha:
                            break
        return min_eval,best_move
