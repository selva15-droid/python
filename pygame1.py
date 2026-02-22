
import pygame
import sys

# Initialize pygame
pygame.init()

# Screen size
width = 1000
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Bouncing Ball")

# Colors
red = (255, 0, 0)
black = (0, 0, 0)

# Ball
ball_radius = 40
ball_x = 100
ball_y = 100
speed = [3, 3]

# Clock
clock = pygame.time.Clock()

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move ball
    ball_x += speed[0]
    ball_y += speed[1]

    # Bounce logic
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= width:
        speed[0] = -speed[0]

    if ball_y - ball_radius <= 0 or ball_y + ball_radius >= height:
        speed[1] = -speed[1]

    # Background
    screen.fill(black)

    # Draw ball
    pygame.draw.circle(screen, red, (ball_x, ball_y), ball_radius)

    # Update display
    pygame.display.flip()
    clock.tick(60)
