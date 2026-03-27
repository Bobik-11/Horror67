import pygame
import sys
import random

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Black Room Walker - Enemy Chase")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)

# Load sounds (make sure these files exist in your project folder)
try:
    pygame.mixer.music.load("background.mp3")
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)  # loop forever

    move_sound = pygame.mixer.Sound("move.wav")
    game_over_sound = pygame.mixer.Sound("gameover.wav")
except:
    move_sound = None
    game_over_sound = None

# Player settings
player_size = 40
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5

# Enemy settings
enemy_size = 30
enemy_speed = 2
enemy_count = 3
enemies = []

for _ in range(enemy_count):
    enemies.append([
        random.randint(0, WIDTH - enemy_size),
        random.randint(0, HEIGHT - enemy_size)
    ])

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

def check_collision(px, py, ex, ey):
    return (px < ex + enemy_size and
            px + player_size > ex and
            py < ey + enemy_size and
            py + player_size > ey)

# Game loop
running = True
game_over = False
played_game_over_sound = False

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # Movement
        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_w]:
            player_y -= player_speed
            moving = True
        if keys[pygame.K_s]:
            player_y += player_speed
            moving = True
        if keys[pygame.K_a]:
            player_x -= player_speed
            moving = True
        if keys[pygame.K_d]:
            player_x += player_speed
            moving = True

        # Play movement sound
        if moving and move_sound:
            move_sound.play()

        # Keep player on screen
        player_x = max(0, min(WIDTH - player_size, player_x))
        player_y = max(0, min(HEIGHT - player_size, player_y))

        # Enemy AI (chase player)
        for enemy in enemies:
            if enemy[0] < player_x:
                enemy[0] += enemy_speed
            elif enemy[0] > player_x:
                enemy[0] -= enemy_speed

            if enemy[1] < player_y:
                enemy[1] += enemy_speed
            elif enemy[1] > player_y:
                enemy[1] -= enemy_speed

            # Check collision
            if check_collision(player_x, player_y, enemy[0], enemy[1]):
                game_over = True

    else:
        # Play game over sound once
        if not played_game_over_sound and game_over_sound:
            game_over_sound.play()
            pygame.mixer.music.stop()
            played_game_over_sound = True

    # Draw
    screen.fill(BLACK)

    # Draw player
    pygame.draw.rect(screen, WHITE, (player_x, player_y, player_size, player_size))

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

    if game_over:
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (WIDTH // 2 - 120, HEIGHT // 2 - 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
