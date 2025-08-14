import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up the display
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("My Pygame Window")

# Rectangle properties
rect_x, rect_y = 100, 100
rect_width, rect_height = 60, 40
rect_speed = 5

# Ball properties
ball_x, ball_y = 400, 300
ball_radius = 20
ball_speed_x, ball_speed_y = 3, 3

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT]:
        rect_x += rect_speed
    if keys[pygame.K_UP]:
        rect_y -= rect_speed
    if keys[pygame.K_DOWN]:
        rect_y += rect_speed

    # Move the ball
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Bounce the ball off the walls
    if ball_x - ball_radius < 0 or ball_x + ball_radius > screen_width:
        ball_speed_x *= -1
    if ball_y - ball_radius < 0 or ball_y + ball_radius > screen_height:
        ball_speed_y *= -1

    # Rectangle and ball collision detection
    rect = pygame.Rect(rect_x, rect_y, rect_width, rect_height)
    ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius * 2, ball_radius * 2)
    if rect.colliderect(ball_rect):
        # Simple bounce: reverse ball direction
        ball_speed_y *= -1
        ball_speed_x *= -1

    # Fill the screen with a color (RGB)
    screen.fill((30, 30, 30))

    # Draw the rectangle
    pygame.draw.rect(screen, (0, 200, 0), rect)

    # Draw the ball
    pygame.draw.circle(screen, (200, 0, 0), (ball_x, ball_y), ball_radius)

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
