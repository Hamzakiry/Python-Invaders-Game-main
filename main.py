import pygame
import sys
import random

pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Space Invaders")

clock = pygame.time.Clock()

# Colors
BG_COLOR = (10, 10, 30)
NEON = (200, 70, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 230, 0)

# Font
font = pygame.font.SysFont("Arial", 40)

score = 0
highscore = 0
lives = 3

# Player
player = pygame.Rect(380, 700, 40, 30)
player_speed = 6

# Bullet
bullet = None
bullet_speed = 8

# Aliens
aliens = []
for row in range(5):
    for col in range(10):
        aliens.append(pygame.Rect(100 + col*60, 100 + row*50, 40, 30))

alien_direction = 1

def draw_neon_border():
    pygame.draw.rect(screen, (120,40,255), (10,10,780,780), 10)
    pygame.draw.rect(screen, NEON, (10,10,780,780), 4)

def draw_ui():
    score_surface = font.render(f"SCORE {score}", True, CYAN)
    screen.blit(score_surface, (30,20))

    high_surface = font.render(f"HIGH {highscore}", True, CYAN)
    screen.blit(high_surface, (550,20))

    level_surface = font.render("LEVEL 01", True, CYAN)
    screen.blit(level_surface, (550,740))

def draw_lives():
    for i in range(lives):
        pygame.draw.rect(screen, CYAN, (30 + i*50, 740, 30,20))

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and bullet is None:
                bullet = pygame.Rect(player.x + 15, player.y, 5, 15)

    # Movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.x > 20:
        player.x -= player_speed

    if keys[pygame.K_RIGHT] and player.x < WIDTH - 60:
        player.x += player_speed

    # Bullet movement
    if bullet:
        bullet.y -= bullet_speed
        if bullet.y < 0:
            bullet = None

    # Alien movement
    move_down = False
    for alien in aliens:
        alien.x += alien_direction

        if alien.right > WIDTH - 20 or alien.left < 20:
            move_down = True

    if move_down:
        alien_direction *= -1
        for alien in aliens:
            alien.y += 20

    # Collision
    if bullet:
        for alien in aliens:
            if alien.colliderect(bullet):
                aliens.remove(alien)
                bullet = None
                score += 100
                break

    # Drawing
    screen.fill(BG_COLOR)

    draw_neon_border()
    draw_ui()
    draw_lives()

    # Player
    pygame.draw.rect(screen, CYAN, player)

    # Bullet
    if bullet:
        pygame.draw.rect(screen, YELLOW, bullet)

    # Aliens
    for alien in aliens:
        pygame.draw.rect(screen, NEON, alien)

    pygame.display.update()
    clock.tick(60)