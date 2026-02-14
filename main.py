import pygame, sys, time
from engine import *
from ai import *

pygame.init()

WIDTH,HEIGHT=900,640
BOARD_SIZE=640
SQ=BOARD_SIZE//8

LIGHT=(240,217,181)
DARK=(181,136,99)
SIDEBAR=(40,40,40)
WHITE_TEXT=(240,240,240)
CHECK_RED=(255,80,80)

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Chess Pro")

font=pygame.font.SysFont("Arial",32)

board=create_board()
turn="white"
selected=None
legal=[]
status=""

white_time=300
black_time=300
last=time.time()
game_over=False

def draw_board():
    for r in range(8):
        for c in range(8):
            color=LIGHT if (r+c)%2==0 else DARK
            pygame.draw.rect(screen,color,(c*SQ,r*SQ,SQ,SQ))
            if selected==(r,c):
                pygame.draw.rect(screen,(255,255,0),(c*SQ,r*SQ,SQ,SQ),4)
            if (r,c) in legal:
                pygame.draw.circle(screen,(0,200,0),
                                   (c*SQ+SQ//2,r*SQ+SQ//2),8)

    if in_check(board,turn):
        kr,kc=find_king(board,turn)
        pygame.draw.rect(screen,CHECK_RED,
                         (kc*SQ,kr*SQ,SQ,SQ),4)

def draw_pieces():
    for r in range(8):
        for c in range(8):
            p=board[r][c]
            if p!="":
                text=font.render(p,True,(0,0,0))
                rect=text.get_rect(center=(c*SQ+SQ//2,r*SQ+SQ//2))
                screen.blit(text,rect)

def format_time(t):
    m=int(t)//60
    s=int(t)%60
    return f"{m:02}:{s:02}"

def draw_sidebar():
    pygame.draw.rect(screen,SIDEBAR,(BOARD_SIZE,0,260,HEIGHT))
    screen.blit(font.render("White",True,WHITE_TEXT),(660,50))
    screen.blit(font.render(format_time(white_time),True,WHITE_TEXT),(660,80))
    screen.blit(font.render("Black",True,WHITE_TEXT),(660,150))
    screen.blit(font.render(format_time(black_time),True,WHITE_TEXT),(660,180))
    screen.blit(font.render(status,True,WHITE_TEXT),(660,260))
    screen.blit(font.render("R - Restart",True,WHITE_TEXT),(660,320))

# ---------------- GAME LOOP ----------------

while True:
    screen.fill((0,0,0))

    now=time.time()
    dt=now-last
    last=now

    if not game_over:
        if turn=="white":
            white_time-=dt
        else:
            black_time-=dt

        if white_time<=0:
            status="Black wins on time!"
            game_over=True
        if black_time<=0:
            status="White wins on time!"
            game_over=True

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_r:
                board=create_board()
                turn="white"
                white_time=300
                black_time=300
                status=""
                game_over=False

        if event.type==pygame.MOUSEBUTTONDOWN and not game_over:
            x,y=pygame.mouse.get_pos()
            if x<BOARD_SIZE:
                r=y//SQ
                c=x//SQ
                if selected:
                    if (r,c) in legal:
                        board[r][c]=board[selected[0]][selected[1]]
                        board[selected[0]][selected[1]]=""
                        turn=opposite(turn)
                        selected=None
                        legal=[]
                        if not has_moves(board,turn):
                            if in_check(board,turn):
                                status="Checkmate!"
                            else:
                                status="Stalemate!"
                            game_over=True
                    else:
                        selected=None
                        legal=[]
                else:
                    piece=board[r][c]
                    if piece!="" and ((turn=="white" and piece.isupper())
                                      or (turn=="black" and piece.islower())):
                        selected=(r,c)
                        legal=get_legal_moves(board,r,c,turn)

    # AI Move
    if turn=="black" and not game_over:
        _,move=minimax(board,3,-999,999,False)
        if move:
            r,c,nr,nc=move
            board[nr][nc]=board[r][c]
            board[r][c]=""
            turn="white"

    draw_board()
    draw_pieces()
    draw_sidebar()

    pygame.display.flip()
