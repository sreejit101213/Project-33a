import pygame
import sys

# Initialize pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("My first game screen")

# Background colour
bg_colour = (58, 58, 58)

# Load image
image = pygame.image.load("picture.png")
image = pygame.transform.scale(image, (300, 300))

# Get rectangle and center it
image_rect = image.get_rect(center=(250, 250))

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(bg_colour)
    screen.blit(image, image_rect)
    pygame.display.update()

pygame.quit()
sys.exit()