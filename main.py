import random
import pygame
import sys

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ZAP - The most lightning fast card game of all time")

RED = (255, 0, 0)
YELLOW = (255, 230, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

title_font = pygame.font.SysFont("Arial", 80, bold=True)
button_font = pygame.font.SysFont("Arial", 40)

running = True

game_started = False
game_mode = ""

computer_players = 1

multiplayer_button = pygame.Rect(300, 300, 400, 70)
computer_button = pygame.Rect(300, 410, 400, 70)

one_player_button = pygame.Rect(100, 350, 250, 70)
two_player_button = pygame.Rect(375, 350, 250, 70)
three_player_button = pygame.Rect(650, 350, 250, 70)

players = 4
current_player = 1
player_cards = [[], [], [], []]

#creating the card deck
colours = ["Red", "Blue", "Green", "Yellow"]

deck = []

for colour in colours:
    for number in range(10):
        deck.append([colour, number])

    random.shuffle(deck)

    #dealing the correct amounts of cards
for player in range(players):
    for card in range(7):
        player_cards[player].append(deck.pop())
top_card = deck.pop()

print("Cards dealt!")

for player in range(players):
    print("Player", player + 1, "has", len(player_cards[player]), "cards")

print("Cards left in deck:", len(deck))
print("Starting card:", top_card)

button = pygame.Rect(0, 0, 300, 80)
button.center = (WIDTH // 2, 480)

while running:

    screen.fill(PURPLE)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if not game_started:
                if button.collidepoint(event.pos):
                    game_started = True

            elif game_mode == "":
                if multiplayer_button.collidepoint(event.pos):
                    game_mode = "Multiplayer"

                if computer_button.collidepoint(event.pos):
                    game_mode = "Computer"

            elif game_mode == "Computer":
                if one_player_button.collidepoint(event.pos):
                    computer_players = 1
                    game_mode = "Ready"

                if two_player_button.collidepoint(event.pos):
                    computer_players = 2
                    game_mode = "Ready"

                if three_player_button.collidepoint(event.pos):
                    computer_players = 3
                    game_mode = "Ready"

    if not game_started:

        title = title_font.render("ZAP", True, YELLOW)
        title_rect = title.get_rect(center=(WIDTH // 2, 140))
        screen.blit(title, title_rect)

        subtitle = button_font.render(
            "The most lightning fast card game of all time",
            True, YELLOW
        )
        subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, 250))
        screen.blit(subtitle, subtitle_rect)

        pygame.draw.rect(screen, YELLOW, button, border_radius=15)

        button_text = button_font.render("START GAME", True, BLACK)
        button_text_rect = button_text.get_rect(center=button.center)
        screen.blit(button_text, button_text_rect)

    elif game_mode == "":

        title = title_font.render("CHOOSE GAME MODE", True, YELLOW)
        screen.blit(title, (100, 100))

        pygame.draw.rect(screen, YELLOW, multiplayer_button)
        pygame.draw.rect(screen, YELLOW, computer_button)

        text = button_font.render("MULTIPLAYER", True, BLACK)
        screen.blit(text, (multiplayer_button.x + 50, multiplayer_button.y + 15))

        text = button_font.render("AGAINST COMPUTER", True, BLACK)
        screen.blit(text, (computer_button.x + 10, computer_button.y + 15))

    elif game_mode == "Computer":

        title = title_font.render("CHOOSE OPPONENTS", True, YELLOW)
        screen.blit(title, (100, 150))

        pygame.draw.rect(screen, YELLOW, one_player_button)
        pygame.draw.rect(screen, YELLOW, two_player_button)
        pygame.draw.rect(screen, YELLOW, three_player_button)

        text = button_font.render("1 COMPUTER", True, BLACK)
        screen.blit(text, (one_player_button.x + 5, 365))

        text = button_font.render("2 COMPUTERS", True, BLACK)
        screen.blit(text, (two_player_button.x + 5, 365))

        text = button_font.render("3 COMPUTERS", True, BLACK)
        screen.blit(text, (three_player_button.x + 5, 365))

    elif game_mode == "Multiplayer":

        game_title = title_font.render("LET'S PLAY ZAP!", True, YELLOW)
        screen.blit(game_title, (250, 100))

        player_text = button_font.render("4 PLAYERS", True, WHITE)
        screen.blit(player_text, (400, 250))

        turn_text = button_font.render("PLAYER 1'S TURN", True, YELLOW)
        screen.blit(turn_text, (350, 350))

    elif game_mode == "Ready":

        game_title = title_font.render("LET'S PLAY ZAP!", True, YELLOW)
        screen.blit(game_title, (250, 100))

        player_text = button_font.render(
            "YOU VS " + str(computer_players) + " COMPUTER(S)",
            True, WHITE
        )
        screen.blit(player_text, (250, 300))

    pygame.display.flip()

pygame.quit()
sys.exit()
