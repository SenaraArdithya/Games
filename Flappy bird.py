import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
width, height = 400, 600
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flappy Bird")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)

# Game variables
bird_x = 50
bird_y = height // 2
bird_width = 34
bird_height = 24
bird_velocity = 0
gravity = 0.5
flap_strength = -10

pipe_width = 70
pipe_height = 400
pipe_gap = 150
pipe_velocity = 3
pipe_frequency = 1500  # milliseconds

score = 0
high_score = 0

# Load images
bird_img = pygame.image.load('Python/Flappy bird.png')
bird_img = pygame.transform.scale(bird_img, (bird_width, bird_height))
bg_img = pygame.image.load('Python/background.png')
bg_img = pygame.transform.scale(bg_img, (width, height))

pipe_img = pygame.image.load('Python/pipe.png')
pipe_img = pygame.transform.scale(pipe_img, (pipe_width, pipe_height))
pipe_img_inverted = pygame.transform.flip(pipe_img, False, True)

font = pygame.font.SysFont(None, 40)

# Functions
def draw_window():
    win.blit(bg_img, (0, 0))
    win.blit(bird_img, (bird_x, bird_y))
    for pipe in pipes:
        win.blit(pipe_img, (pipe['x'], pipe['y']))
        win.blit(pipe_img_inverted, (pipe['x'], pipe['y'] - pipe_height - pipe_gap))
    score_text = font.render(f"Score: {score}", True, black)
    win.blit(score_text, (10, 10))
    high_score_text = font.render(f"High Score: {high_score}", True, black)
    win.blit(high_score_text, (10, 50))
    pygame.display.update()

def check_collision():
    for pipe in pipes:
        if (bird_x + bird_width > pipe['x'] and bird_x < pipe['x'] + pipe_width) and (bird_y < pipe['y'] or bird_y + bird_height > pipe['y'] - pipe_gap):
            return True
    if bird_y <= 0 or bird_y >= height - bird_height:
        return True
    return False

def reset_game():
    global bird_y, bird_velocity, pipes, score
    bird_y = height // 2
    bird_velocity = 0
    pipes = [{'x': width + i * 200, 'y': random.randint(pipe_gap + 100, height - 100)} for i in range(3)]
    score = 0

# Pipes
pipes = [{'x': width + i * 200, 'y': random.randint(pipe_gap + 100, height - 100)} for i in range(3)]

# Main game loop
clock = pygame.time.Clock()
running = True
reset_game()

pipe_timer = pygame.USEREVENT + 1
pygame.time.set_timer(pipe_timer, pipe_frequency)

while running:
    clock.tick(30)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = flap_strength
        if event.type == pipe_timer:
            pipes.append({'x': width, 'y': random.randint(pipe_gap + 100, height - 100)})
    
    bird_velocity += gravity
    bird_y += bird_velocity
    
    for pipe in pipes:
        pipe['x'] -= pipe_velocity
    pipes = [pipe for pipe in pipes if pipe['x'] + pipe_width > 0]
    
    if pipes and pipes[0]['x'] + pipe_width < bird_x:
        pipes.pop(0)
        score += 1
        if score > high_score:
            high_score = score
    
    if check_collision():
        reset_game()
    
    draw_window()

pygame.quit()
