import pygame
import sys

pygame.init()

# Fönster
WIDTH, HEIGHT = 600, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

# Färger
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (200,0,0)
BLUE = (0,0,200)

# Fråga hur många rundor
antal_rundor = int(input("Hur många rundor vill du spela? "))
spelade_rundor = 0
poang_X = 0
poang_O = 0

# Spelplan
board = [["" for _ in range(3)] for _ in range(3)]

spelare = "X"

print("Tic Tac Toe startar!")
print("Spelare X börjar")

# Rita bräda
def rita_brada():
    WIN.fill(WHITE)

    pygame.draw.line(WIN, BLACK, (WIDTH/3,0),(WIDTH/3,HEIGHT),5)
    pygame.draw.line(WIN, BLACK, (2*WIDTH/3,0),(2*WIDTH/3,HEIGHT),5)
    pygame.draw.line(WIN, BLACK, (0,HEIGHT/3),(WIDTH,HEIGHT/3),5)
    pygame.draw.line(WIN, BLACK, (0,2*HEIGHT/3),(WIDTH,2*HEIGHT/3),5)

    font = pygame.font.SysFont(None,150)

    for row in range(3):
        for col in range(3):
            if board[row][col] != "":
                color = RED if board[row][col] == "X" else BLUE
                text = font.render(board[row][col], True, color)
                WIN.blit(text,(col*WIDTH/3+60,row*HEIGHT/3+40))

    pygame.display.update()


# Kolla vinst
def kolla_vinst():
    for i in range(3):
        if board[i][0]==board[i][1]==board[i][2] and board[i][0]!="":
            return True
        if board[0][i]==board[1][i]==board[2][i] and board[0][i]!="":
            return True

    if board[0][0]==board[1][1]==board[2][2] and board[0][0]!="":
        return True

    if board[0][2]==board[1][1]==board[2][0] and board[0][2]!="":
        return True

    return False


# Kolla oavgjort
def kolla_oavgjort():
    for row in board:
        for cell in row:
            if cell == "":
                return False
    return True


# Nollställ brädan
def reset_board():
    global board
    board = [["" for _ in range(3)] for _ in range(3)]


# Huvudloop
running = True

while running:

    rita_brada()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos
            row = y // (HEIGHT//3)
            col = x // (WIDTH//3)

            if board[row][col] == "":

                board[row][col] = spelare

                if kolla_vinst():
                    print(f"{spelare} vann!")

                    if spelare == "X":
                        poang_X += 1
                    else:
                        poang_O += 1

                    spelade_rundor += 1
                    reset_board()

                elif kolla_oavgjort():
                    print("Oavgjort!")
                    spelade_rundor += 1
                    reset_board()

                # byt spelare
                if spelare == "X":
                    spelare = "O"
                else:
                    spelare = "X"

    # Stoppa spelet när rundorna är slut
    if spelade_rundor >= antal_rundor:
        print("Spelet är slut!")
        print("Poäng:")
        print("X:", poang_X)
        print("O:", poang_O)
        running = False