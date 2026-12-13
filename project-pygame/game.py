
import pygame
import random
import sys

pygame.init()

WIDTH = 800
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Monkey Jumping Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Colours
SKY = (135, 206, 235)
GREEN = (50, 160, 60)
BROWN = (120, 75, 30)

# Monkey
monkey = pygame.Rect(100, 290, 50, 50)
velocity = 0
gravity = 0.8
jump_power = -15

# Obstacle
obstacle = pygame.Rect(800, 300, 35, 40)
obstacle_speed = 6

# Banana
banana = pygame.Rect(600, 220, 25, 25)

score = 0
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and monkey.bottom >= 340 and not game_over:
                velocity = jump_power

            if event.key == pygame.K_r and game_over:
                monkey.y = 290
                obstacle.x = 800
                banana.x = 600
                velocity = 0
                score = 0
                game_over = False

    if not game_over:
        velocity += gravity
        monkey.y += velocity

        if monkey.bottom >= 340:
            monkey.bottom = 340
            velocity = 0

        obstacle.x -= obstacle_speed
        banana.x -= obstacle_speed

        if obstacle.right < 0:
            obstacle.left = WIDTH
            score += 1

        if banana.right < 0:
            banana.left = WIDTH + random.randint(100, 300)

        if monkey.colliderect(obstacle):
            game_over = True

        if monkey.colliderect(banana):
            score += 5
            banana.left = WIDTH + random.randint(200, 400)

    # Drawing
    screen.fill(SKY)

    pygame.draw.rect(screen, GREEN, (0, 340, WIDTH, 60))

    pygame.draw.rect(screen, BROWN, monkey)
    monkey_text = font.render("🐵", True, (0, 0, 0))
    screen.blit(monkey_text, (monkey.x, monkey.y))

    pygame.draw.rect(screen, GREEN, obstacle)
    pygame.draw.rect(screen, (255, 220, 0), banana)

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (20, 20))

    if game_over:
        text = font.render("GAME OVER! Press R to Restart", True, (200, 0, 0))
        screen.blit(text, (180, 180))

    pygame.display.update()
    clock.tick(60)
