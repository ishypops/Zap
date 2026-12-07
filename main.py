import pygame
import sys

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen =pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ZAP - The most lightning fast card game of all time")


RED = (255, 0, 0)
YELLOW = (255, 230, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
BLACK = (0, 0, 0)



title_font = pygame.font.SysFont("Arial", 80, bold=True)
button_font = pygame.font.SysFont("Arial", 40)
button_font = pygame.font.SysFont("Arial", 40)


running = True

game_started = False
players = 4
current_player = 1
player_cards = [[], [], [], []]

button = pygame.Rect(0, 0, 300, 80)
button.center = (WIDTH // 2, 480)


while running:

    screen.fill(PURPLE) # type: ignore

    title = title_font.render("ZAP", True, YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, 140))
    screen.blit(title, title_rect)
    
    subtitle = title_font.render(
    "The most lightning fast card game of all time",
    True,
    YELLOW
)

    subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, 230))
    screen.blit(subtitle, subtitle_rect)


    pygame.draw.rect(screen, YELLOW, button, border_radius=15)

    button_text = button_font.render(
        "START GAME", True, BLACK
    )

    button_text_rect = button_text.get_rect(center=button.center)
    screen.blit(button_text, button_text_rect)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button.collidepoint(event.pos):
                game_started = True

    pygame.display.flip()

pygame.quit()
sys.exit()