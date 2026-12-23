import pygame

# CONFIGURATION
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (20, 20, 40)
BALL_COLOR = (255, 200, 60)
BALL_RADIUS = 15

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animation")
clock = pygame.time.Clock()

# BALL
ball_x = 50.0
ball_y = HEIGHT / 2
ball_velocity_x = 300.0

running = True
while running:
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill(BACKGROUND_COLOR)
    pygame.draw.circle(screen, BALL_COLOR, (ball_x, ball_y), BALL_RADIUS)
    pygame.display.flip()

pygame.quit()
