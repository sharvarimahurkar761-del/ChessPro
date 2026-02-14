import copy

# ---------------- BOARD CREATION ----------------
def create_board():
    return [
        ["r","n","b","q","k","b","n","r"],
        ["p","p","p","p","p","p","p","p"],
        ["","","","","","","",""],
        ["","","","","","","",""],
        ["","","","","","","",""],
        ["","","","","","","",""],
        ["P","P","P","P","P","P","P","P"],
        ["R","N","B","Q","K","B","N","R"],
    ]

# ---------------- HELPER FUNCTIONS ----------------
def is_white(p): return p.isupper()
def is_black(p): return p.islower()
def opposite(turn): return "black" if turn=="white" else "white"

# ---------------- BASIC MOVE GENERATION ----------------
def get_raw_moves(board, r, c):
    piece = board[r][c]
    moves = []

    if piece == "":
        return moves

    # Sliding pieces directions
    directions = {
        "r": [(1,0),(-1,0),(0,1),(0,-1)],
        "b": [(1,1),(1,-1),(-1,1),(-1,-1)],
        "q": [(1,0),(-1,0),(0,1),(0,-1),
              (1,1),(1,-1),(-1,1),(-1,-1)]
    }

    # --------- Pawn Moves ----------
    if piece.lower() == "p":
        dir = -1 if is_white(piece) else 1
        start_row = 6 if is_white(piece) else 1

        # One step forward
        if 0 <= r + dir < 8 and board[r + dir][c] == "":
            moves.append((r + dir, c))

            # Two steps forward if on starting row and path is clear
            if r == start_row and board[r + 2*dir][c] == "":
                moves.append((r + 2*dir, c))

        # Diagonal captures
        for dc in [-1, 1]:
            nr, nc = r + dir, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                target = board[nr][nc]
                if target != "" and is_white(piece) != is_white(target):
                    moves.append((nr, nc))

    # --------- Rook, Bishop, Queen ----------
    elif piece.lower() in ["r","b","q"]:
        for dr,dc in directions[piece.lower()]:
            nr, nc = r+dr, c+dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                if board[nr][nc] == "":
                    moves.append((nr, nc))
                else:
                    if is_white(piece) != is_white(board[nr][nc]):
                        moves.append((nr, nc))
                    break
                nr += dr
                nc += dc

    # --------- Knight ----------
    elif piece.lower() == "n":
        for dr,dc in [(2,1),(2,-1),(-2,1),(-2,-1),
                      (1,2),(1,-2),(-1,2),(-1,-2)]:
            nr,nc = r+dr, c+dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                if board[nr][nc] == "" or is_white(piece) != is_white(board[nr][nc]):
                    moves.append((nr,nc))

    # --------- King ----------
    elif piece.lower() == "k":
        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                if dr != 0 or dc != 0:
                    nr,nc = r+dr, c+dc
                    if 0 <= nr < 8 and 0 <= nc < 8:
                        if board[nr][nc] == "" or is_white(piece) != is_white(board[nr][nc]):
                            moves.append((nr,nc))

    return moves

# ---------------- CHECK LOGIC ----------------
def find_king(board, turn):
    king = "K" if turn=="white" else "k"
    for r in range(8):
        for c in range(8):
            if board[r][c] == king:
                return (r,c)

def in_check(board, turn):
    kr, kc = find_king(board, turn)
    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if piece != "" and ((turn=="white" and is_black(piece)) or
                                (turn=="black" and is_white(piece))):
                if (kr,kc) in get_raw_moves(board,r,c):
                    return True
    return False

# --------------- LEGAL MOVE FILTERING ----------------
def get_legal_moves(board, r, c, turn):
    moves = []
    raw = get_raw_moves(board,r,c)
    for nr,nc in raw:
        temp = copy.deepcopy(board)
        temp[nr][nc] = temp[r][c]
        temp[r][c] = ""
        if not in_check(temp, turn):
            moves.append((nr,nc))
    return moves

def has_moves(board, turn):
    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if piece != "" and ((turn=="white" and is_white(piece)) or
                                (turn=="black" and is_black(piece))):
                if get_legal_moves(board,r,c,turn):
                    return True
    return False
