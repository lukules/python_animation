import pygame

# Configuration
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (20, 20, 40)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animation")
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND_COLOR)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
