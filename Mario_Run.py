import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
width, height = 800, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Mario Runner")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)

# Game variables
mario_x = 50
mario_y = height - 100
mario_width = 50
mario_height = 80
mario_velocity_y = 0
gravity = 0.8
jump_strength = -20
ground_level = height - 30

obstacle_width = 50
obstacle_height = 70
obstacle_velocity = 5
obstacle_frequency = 5000  # milliseconds

coin_width = 30
coin_height = 30
coin_frequency = 2500  # milliseconds

score = 0
high_score = 0

# Load images
mario_img = pygame.image.load('mario.png')
mario_img = pygame.transform.scale(mario_img, (mario_width, mario_height))
bg_img = pygame.image.load('mario background.jpg')
bg_img = pygame.transform.scale(bg_img, (width, height))
obstacle_img = pygame.image.load('mario pipe.png')
obstacle_img = pygame.transform.scale(obstacle_img, (obstacle_width, obstacle_height))
coin_img = pygame.image.load('mario coin.png')
coin_img = pygame.transform.scale(coin_img, (coin_width, coin_height))

# Font
font = pygame.font.SysFont(None, 40)

# Functions
def draw_window():
    win.blit(bg_img, (0, 0))
    win.blit(mario_img, (mario_x, mario_y))
    for obstacle in obstacles:
        win.blit(obstacle_img, (obstacle['x'], obstacle['y']))
    for coin in coins:
        win.blit(coin_img, (coin['x'], coin['y']))
    score_text = font.render(f"Score: {score}", True, black)
    win.blit(score_text, (10, 10))
    high_score_text = font.render(f"High Score: {high_score}", True, black)
    win.blit(high_score_text, (10, 50))
    pygame.display.update()

def check_collision():
    for obstacle in obstacles:
        if mario_x < obstacle['x'] + obstacle_width and mario_x + mario_width > obstacle['x']:
            if mario_y + mario_height > obstacle['y']:
                return True
    return False

def check_coin_collection():
    global score
    for coin in coins:
        if mario_x < coin['x'] + coin_width and mario_x + mario_width > coin['x']:
            if mario_y < coin['y'] + coin_height and mario_y + mario_height > coin['y']:
                coins.remove(coin)
                score += 5

def reset_game():
    global mario_y, mario_velocity_y, obstacles, coins, score
    mario_y = ground_level - mario_height
    mario_velocity_y = 0
    obstacles = [{'x': width + i * 300, 'y': ground_level - obstacle_height} for i in range(3)]
    coins = [{'x': width + 150 + i * 500, 'y': ground_level - mario_height - 100} for i in range(2)]
    score = 0

# Obstacles and Coins
obstacles = [{'x': width + i * 300, 'y': ground_level - obstacle_height} for i in range(3)]
coins = [{'x': width + 150 + i * 500, 'y': ground_level - mario_height - 100} for i in range(2)]

# Main game loop
clock = pygame.time.Clock()
running = True
reset_game()

obstacle_timer = pygame.USEREVENT + 1
coin_timer = pygame.USEREVENT + 2
pygame.time.set_timer(obstacle_timer, obstacle_frequency)
pygame.time.set_timer(coin_timer, coin_frequency)

while running:
    clock.tick(30)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and mario_y == ground_level - mario_height:
                mario_velocity_y = jump_strength
        if event.type == obstacle_timer:
            obstacles.append({'x': width, 'y': ground_level - obstacle_height})
        if event.type == coin_timer:
            coins.append({'x': width, 'y': ground_level - mario_height - 100})
    
    mario_velocity_y += gravity
    mario_y += mario_velocity_y
    
    if mario_y > ground_level - mario_height:
        mario_y = ground_level - mario_height
        mario_velocity_y = 0
    
    for obstacle in obstacles:
        obstacle['x'] -= obstacle_velocity
    obstacles = [obstacle for obstacle in obstacles if obstacle['x'] + obstacle_width > 0]
    
    for coin in coins:
        coin['x'] -= obstacle_velocity
    coins = [coin for coin in coins if coin['x'] + coin_width > 0]
    
    check_coin_collection()
    
    if obstacles and obstacles[0]['x'] + obstacle_width < mario_x:
        obstacles.pop(0)
        score += 1
        if score > high_score:
            high_score = score
    
    if check_collision():
        reset_game()
    
    draw_window()

pygame.quit()
