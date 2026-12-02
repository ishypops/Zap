import pygame
import sys

pygame.ini()

WIDTH = 1000
HEIGHT = 700

screen =pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ZAP - The most lightning fast card game of all time")


RED = (255, 0, 0)
YELLOW = (255, 230, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)



title_font = pygame.font.SysFont("Arial", 80, bold=True)
button_font = pygame.font.SysFont("Arial", 40)

running = True

while running:

    screen.fill(PURPLE) # type: ignore

    title = title_font.render("ZAP", True, YELLOW)
    screen.blit(title, (400, 100))

    button = pygame.Rect(350, 400, 300, 80)

    pygame.draw.rect(screen, YELLOW, button, border_radius=15)

    button_text = button_font.render(
        "START GAME", True, BLACK
    )

    screen.blit(button_text, (390, 420))

    for event in pygame.event.get():





