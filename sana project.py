import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shooting Game")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

# Player
player = pygame.Rect(380, 520, 40, 40)
player_speed = 5

# Bullet
bullets = []
bullet_speed = 7

# Enemy
enemy = pygame.Rect(random.randint(0, 760), 0, 40, 40)
enemy_speed = 3

clock = pygame.time.Clock()
score = 0
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

game_over = False

while True:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            # Shoot bullet
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append(pygame.Rect(player.centerx - 5, player.y, 10, 20))

            # Restart on R key after game over
            if event.key == pygame.K_r and game_over:
                player.x = 380
                enemy.x = random.randint(0, 760)
                enemy.y = 0
                bullets.clear()
                score = 0
                game_over = False

    if not game_over:
        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x > 0:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.x < WIDTH - player.width:
            player.x += player_speed

        # Bullet movement
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.y < 0:
                bullets.remove(bullet)
                continue

            # Bullet hits enemy → score up
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemy.x = random.randint(0, 760)
                enemy.y = 0
                score += 1
                enemy_speed += 0.2  # speed up slightly each hit

        # Enemy movement
        enemy.y += enemy_speed

        # Enemy reaches bottom → reset (no penalty, just resets)
        if enemy.y > HEIGHT:
            enemy.x = random.randint(0, 760)
            enemy.y = 0

        # Enemy touches player → GAME OVER
        if enemy.colliderect(player):
            game_over = True

    # Draw player, enemy, bullets
    pygame.draw.rect(screen, RED, player)
    pygame.draw.rect(screen, BLACK, enemy)
    for bullet in bullets:
        pygame.draw.rect(screen, BLUE, bullet)

    # Score display
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Game Over screen
    if game_over:
        go_text = big_font.render("GAME OVER", True, RED)
        screen.blit(go_text, (WIDTH // 2 - go_text.get_width() // 2, HEIGHT // 2 - 60))

        final_score = font.render(f"Final Score: {score}", True, BLACK)
        screen.blit(final_score, (WIDTH // 2 - final_score.get_width() // 2, HEIGHT // 2 + 10))

        restart_text = font.render("Press R to Restart", True, BLACK)
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 55))

    pygame.display.update()