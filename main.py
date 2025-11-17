import pygame
import sys

pygame.init()

# Ukuran Layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Desa Nusantara - Prototype")

clock = pygame.time.Clock()

# Player Setup
player_pos = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
player_speed = 4
player_color = (0, 0, 0)
player_size = 25

running = True
while running:
    dt = clock.tick(60) / 1000 #frame rate stabil
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # Input Keyboard
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= player_speed
    if keys[pygame.K_s]:
        player_pos.y += player_speed
    if keys[pygame.K_a]:
        player_pos.x -= player_speed
    if keys[pygame.K_d]:
        player_pos.x += player_speed

    # Render
    screen.fill(( 77, 148, 89 ))
    pygame.draw.rect(screen, player_color, (player_pos.x, player_pos.y, player_size, player_size))
    
    pygame.display.flip()