import pygame
import sys

# Initialize Pygame
pygame.init()

# 1. Set up window size
window_size = (500, 500)
screen = pygame.display.set_mode(window_size)

# 2. Set caption
pygame.display.set_caption("My first game screen")

# 3. Load and scale image

image = pygame.image.load("pngimg.com - alien_PNG64.png")

image = pygame.transform.scale(image, (300, 300))

# 3.1 Calculate position to center the image
image_rect = image.get_rect(center=(250, 250))  # Center of the window

# 4. Set background color
background_color = (58, 58, 58)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with grey background
    screen.fill(background_color)

    # Draw the image at the center
    screen.blit(image, image_rect)

    # Update the display
    pygame.display.flip()

# Quit the game
pygame.quit()
sys.exit()
