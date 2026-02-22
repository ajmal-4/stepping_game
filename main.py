import pygame
import sys

pygame.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tiger Race")

clock = pygame.time.Clock()

# ---------------- LOAD TRACK ----------------
track = pygame.image.load("assets/track.png")
track = pygame.transform.scale(track, (WIDTH, HEIGHT))

# ---------------- FONTS ----------------
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 120, 255)
GRAY = (200, 200, 200)
ORANGE = (255, 165, 0)
RED = (200, 0, 0)

# ---------------- ALIGNMENT ----------------
PLAYER_SIZE = 50

START_Y = 538
FINISH_Y = 45

LANE_1_X = 162
LANE_2_X = 292

MOVE_SPEED = 20

# ---------------- POSITIONS ----------------
def reset_positions():
    global tiger1_y, tiger2_y
    tiger1_y = START_Y
    tiger2_y = START_Y

reset_positions()

# ---------------- INPUT BOXES ----------------
input1 = ""
input2 = ""
active_box = None

box1 = pygame.Rect(150, 200, 200, 50)
box2 = pygame.Rect(150, 300, 200, 50)
start_button = pygame.Rect(180, 400, 140, 50)

# ---------------- RESULT BUTTONS ----------------
play_again_button = pygame.Rect(150, 380, 200, 55)
new_game_button = pygame.Rect(150, 450, 200, 55)

# ---------------- GAME STATE ----------------
game_state = "menu"
countdown_start = 0
winner = None

# =========================================================
while True:

    screen.fill(WHITE)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ================= MENU =================
        if game_state == "menu":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if box1.collidepoint(event.pos):
                    active_box = 1

                elif box2.collidepoint(event.pos):
                    active_box = 2

                elif start_button.collidepoint(event.pos):
                    if input1 and input2:
                        reset_positions()
                        game_state = "countdown"
                        countdown_start = pygame.time.get_ticks()

            if event.type == pygame.KEYDOWN:

                if active_box == 1:
                    if event.key == pygame.K_BACKSPACE:
                        input1 = input1[:-1]
                    else:
                        input1 += event.unicode

                if active_box == 2:
                    if event.key == pygame.K_BACKSPACE:
                        input2 = input2[:-1]
                    else:
                        input2 += event.unicode

        # ================= GAME CONTROLS =================
        elif game_state == "game" and winner is None:

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    tiger1_y -= MOVE_SPEED

                if event.key == pygame.K_l:
                    tiger2_y -= MOVE_SPEED

        # ================= RESULT BUTTON CLICKS =================
        if winner:

            if event.type == pygame.MOUSEBUTTONDOWN:

                if play_again_button.collidepoint(event.pos):
                    reset_positions()
                    winner = None
                    game_state = "countdown"
                    countdown_start = pygame.time.get_ticks()

                if new_game_button.collidepoint(event.pos):
                    input1 = ""
                    input2 = ""
                    winner = None
                    game_state = "menu"

    # ================= MENU DRAW =================
    if game_state == "menu":

        title = font.render("Enter Player Names", True, BLACK)
        screen.blit(title, (130, 120))

        pygame.draw.rect(screen, GRAY, box1)
        pygame.draw.rect(screen, GRAY, box2)

        screen.blit(font.render(input1, True, BLACK), (box1.x + 10, box1.y + 10))
        screen.blit(font.render(input2, True, BLACK), (box2.x + 10, box2.y + 10))

        pygame.draw.rect(screen, GREEN, start_button)
        screen.blit(font.render("START", True, WHITE),
                    (start_button.x + 25, start_button.y + 10))

    # ================= COUNTDOWN =================
    elif game_state == "countdown":

        # 🔹 draw track as background
        screen.blit(track, (0, 0))

        current_time = pygame.time.get_ticks()
        seconds = (current_time - countdown_start) // 1000
        remaining = 3 - seconds

        if remaining > 0:
            text = big_font.render(str(remaining), True, WHITE)
            screen.blit(text, (WIDTH // 2 - 20, HEIGHT // 2 - 50))
        else:
            go_text = big_font.render("GO!", True, GREEN)
            screen.blit(go_text, (WIDTH // 2 - 70, HEIGHT // 2 - 50))

        if seconds > 3:
            game_state = "game"

    # ================= GAME DRAW =================
    elif game_state in ["game"]:

        screen.blit(track, (0, 0))

        # pygame.draw.rect(screen, ORANGE, (LANE_1_X, tiger1_y, PLAYER_SIZE, PLAYER_SIZE))
        # pygame.draw.rect(screen, BLACK, (LANE_2_X, tiger2_y, PLAYER_SIZE, PLAYER_SIZE))

        tiger_img = pygame.image.load("assets/tiger_topview.png")
        tiger_img = pygame.transform.scale(tiger_img, (PLAYER_SIZE, PLAYER_SIZE))

        screen.blit(tiger_img,  (LANE_1_X, tiger1_y))
        screen.blit(tiger_img, (LANE_2_X, tiger2_y))


        screen.blit(font.render(input1, True, WHITE), (LANE_1_X - 10, tiger1_y + 60))
        screen.blit(font.render(input2, True, WHITE), (LANE_2_X - 10, tiger2_y + 60))

        # WIN CHECK
        if tiger1_y <= FINISH_Y and winner is None:
            winner = input1 + " Wins!"

        if tiger2_y <= FINISH_Y and winner is None:
            winner = input2 + " Wins!"

    # ================= RESULT OVERLAY =================
    if winner:

        # Dark transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        win_text = big_font.render(winner, True, WHITE)
        screen.blit(win_text, (90, 200))

        pygame.draw.rect(screen, GREEN, play_again_button)
        pygame.draw.rect(screen, BLUE, new_game_button)

        screen.blit(font.render("PLAY AGAIN", True, WHITE),
                    (play_again_button.x + 25, play_again_button.y + 12))

        screen.blit(font.render("NEW GAME", True, WHITE),
                    (new_game_button.x + 35, new_game_button.y + 12))

    pygame.display.update()
    clock.tick(60)
