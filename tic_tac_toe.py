import pygame
import sys

# Initialize pygame
pygame.init()

# Set up display
width, height = 300, 300
line_color = (0, 0, 0)
bg_color = (25, 5, 255)
win = pygame.display.set_mode((width, height))
pygame.display.set_caption('Tic Tac Toe')

# Board
board = [[None]*3, [None]*3, [None]*3]

# Constants
X = "X"
O = "O"
current_player = X
winner = None
draw = False

# Fonts
font = pygame.font.SysFont(None, 55)

def draw_lines():
    # Draw vertical lines
    pygame.draw.line(win, line_color, (width/3, 0), (width/3, height), 7)
    pygame.draw.line(win, line_color, (width*2/3, 0), (width*2/3, height), 7)
    # Draw horizontal lines
    pygame.draw.line(win, line_color, (0, height/3), (width, height/3), 7)
    pygame.draw.line(win, line_color, (0, height*2/3), (width, height*2/3), 7)

def draw_figures():
    for row in range(3):
        for col in range(3):
            if board[row][col] == X:
                pygame.draw.line(win, line_color, (col * 100 + 15, row * 100 + 15), (col * 100 + 85, row * 100 + 85), 15)
                pygame.draw.line(win, line_color, (col * 100 + 85, row * 100 + 15), (col * 100 + 15, row * 100 + 85), 15)
            elif board[row][col] == O:
                pygame.draw.circle(win, line_color, (col * 100 + 50, row * 100 + 50), 38, 15)

def check_winner():
    global winner, draw
    # Check rows
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            winner = board[row][0]
            return
    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            winner = board[0][col]
            return
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        winner = board[0][0]
        return
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        winner = board[0][2]
        return
    # Check draw
    if all([all(row) for row in board]) and winner is None:
        draw = True

def draw_winner():
    if winner or draw:
        win.fill(bg_color)
        text = font.render(f"{winner} Wins!" if winner else "It's a Draw!", True, line_color)
        win.blit(text, (width/6, height/3))
        pygame.display.update()
        pygame.time.delay(3000)
        reset_game()

def reset_game():
    global board, winner, current_player, draw
    board = [[None]*3, [None]*3, [None]*3]
    winner = None
    draw = False
    current_player = X

def main():
    global current_player

    # Main loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouseX = event.pos[0] // 100
                mouseY = event.pos[1] // 100
                if board[mouseY][mouseX] is None:
                    board[mouseY][mouseX] = current_player
                    current_player = O if current_player == X else X
                    check_winner()

        win.fill(bg_color)
        draw_lines()
        draw_figures()
        draw_winner()
        pygame.display.update()

main()
