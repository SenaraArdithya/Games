import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
width, height = 800, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Dino Runner")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)

# Game variables
dino_x = 50
dino_y = height - 70
dino_width = 80  # Increased width
dino_height = 120  # Increased height
dino_velocity_y = 0
gravity = 0.8
jump_strength = -15
ground_level = height - 30

obstacle_width = 20
obstacle_height = 40
obstacle_velocity = 5
obstacle_frequency = 1500  # milliseconds

score = 0
high_score = 0

# Load images
dino_img = pygame.image.load('Python/dino n.png')
dino_img = pygame.transform.scale(dino_img, (dino_width, dino_height))
bg_img = pygame.image.load('Python/dino b.webp')
bg_img = pygame.transform.scale(bg_img, (width, height))

# Font
font = pygame.font.SysFont(None, 40)

# Functions
def draw_window():
    win.blit(bg_img, (0, 0))
    win.blit(dino_img, (dino_x, dino_y))
    for obstacle in obstacles:
        pygame.draw.rect(win, green, (obstacle['x'], obstacle['y'], obstacle_width, obstacle_height))
    score_text = font.render(f"Score: {score}", True, black)
    win.blit(score_text, (10, 10))
    high_score_text = font.render(f"High Score: {high_score}", True, black)
    win.blit(high_score_text, (10, 50))
    pygame.display.update()

def check_collision():
    for obstacle in obstacles:
        if dino_x < obstacle['x'] + obstacle_width and dino_x + dino_width > obstacle['x']:
            if dino_y + dino_height > obstacle['y']:
                return True
    return False

def reset_game():
    global dino_y, dino_velocity_y, obstacles, score
    dino_y = ground_level - dino_height
    dino_velocity_y = 0
    obstacles = [{'x': width + i * 200, 'y': ground_level - obstacle_height} for i in range(3)]
    score = 0

# Obstacles
obstacles = [{'x': width + i * 200, 'y': ground_level - obstacle_height} for i in range(3)]

# Main game loop
clock = pygame.time.Clock()
running = True
reset_game()

obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, obstacle_frequency)

while running:
    clock.tick(30)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and dino_y == ground_level - dino_height:
                dino_velocity_y = jump_strength
        if event.type == obstacle_timer:
            obstacles.append({'x': width, 'y': ground_level - obstacle_height})
    
    dino_velocity_y += gravity
    dino_y += dino_velocity_y
    
    if dino_y > ground_level - dino_height:
        dino_y = ground_level - dino_height
        dino_velocity_y = 0
    
    for obstacle in obstacles:
        obstacle['x'] -= obstacle_velocity
    obstacles = [obstacle for obstacle in obstacles if obstacle['x'] + obstacle_width > 0]
    
    if obstacles and obstacles[0]['x'] + obstacle_width < dino_x:
        obstacles.pop(0)
        score += 1
        if score > high_score:
            high_score = score
    
    if check_collision():
        reset_game()
    
    draw_window()

pygame.quit()

