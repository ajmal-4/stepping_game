import pygame
import sys

pygame.init()

# ---------------- FULLSCREEN SETUP ----------------
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Tiger Race")

clock = pygame.time.Clock()

# ---------------- SCALE FACTORS (based on your original 500x600) ----------------
scale_x = WIDTH / 500
scale_y = HEIGHT / 600

# ---------------- LOAD TRACK ----------------
track = pygame.image.load("assets/track.png")
track = pygame.transform.scale(track, (WIDTH, HEIGHT))

# ---------------- FONTS ----------------
font = pygame.font.SysFont(None, int(40 * scale_y))
big_font = pygame.font.SysFont(None, int(70 * scale_y))

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 120, 255)
GRAY = (200, 200, 200)

# ---------------- ALIGNMENT (SCALED) ----------------
PLAYER_SIZE = int(50 * scale_y)

START_Y = int(538 * scale_y)
FINISH_Y = int(45 * scale_y)

LANE_1_X = int(162 * scale_x)
LANE_2_X = int(292 * scale_x)

MOVE_SPEED = int(20 * scale_y)

# ---------------- LOAD TIGER ----------------
tiger_img = pygame.image.load("assets/tiger_topview.png")
tiger_img = pygame.transform.scale(tiger_img, (PLAYER_SIZE, PLAYER_SIZE))

# ---------------- POSITIONS ----------------
def reset_positions():
    global tiger1_y, tiger2_y
    tiger1_y = START_Y
    tiger2_y = START_Y

reset_positions()

# ---------------- INPUT BOXES (SCALED) ----------------
input1 = ""
input2 = ""
active_box = None

box1 = pygame.Rect(int(150 * scale_x), int(200 * scale_y), int(200 * scale_x), int(50 * scale_y))
box2 = pygame.Rect(int(150 * scale_x), int(300 * scale_y), int(200 * scale_x), int(50 * scale_y))
start_button = pygame.Rect(int(180 * scale_x), int(400 * scale_y), int(140 * scale_x), int(50 * scale_y))

# ---------------- RESULT BUTTONS ----------------
play_again_button = pygame.Rect(int(150 * scale_x), int(380 * scale_y), int(200 * scale_x), int(55 * scale_y))
new_game_button = pygame.Rect(int(150 * scale_x), int(450 * scale_y), int(200 * scale_x), int(55 * scale_y))

# ---------------- GAME STATE ----------------
game_state = "menu"
countdown_start = 0
winner = None

# =========================================================
while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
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

        # ================= RESULT BUTTONS =================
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

        screen.fill(WHITE)

        title = font.render("Enter Player Names", True, BLACK)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, int(120 * scale_y)))

        pygame.draw.rect(screen, GRAY, box1)
        pygame.draw.rect(screen, GRAY, box2)

        screen.blit(font.render(input1, True, BLACK), (box1.x + 10, box1.y + 10))
        screen.blit(font.render(input2, True, BLACK), (box2.x + 10, box2.y + 10))

        pygame.draw.rect(screen, GREEN, start_button)
        screen.blit(font.render("START", True, WHITE),
                    (start_button.x + 20, start_button.y + 10))

    # ================= COUNTDOWN =================
    elif game_state == "countdown":

        screen.blit(track, (0, 0))
        screen.blit(tiger_img, (LANE_1_X, tiger1_y))
        screen.blit(tiger_img, (LANE_2_X, tiger2_y))

        current_time = pygame.time.get_ticks()
        seconds = (current_time - countdown_start) // 1000
        remaining = 3 - seconds

        if remaining > 0:
            text = big_font.render(str(remaining), True, WHITE)
        else:
            text = big_font.render("GO!", True, GREEN)

        screen.blit(text, (WIDTH // 2 - text.get_width() // 2,
                           HEIGHT // 2 - text.get_height() // 2))

        if seconds > 3:
            game_state = "game"

    # ================= GAME DRAW =================
    elif game_state == "game":

        screen.blit(track, (0, 0))

        screen.blit(tiger_img, (LANE_1_X, tiger1_y))
        screen.blit(tiger_img, (LANE_2_X, tiger2_y))

        screen.blit(font.render(input1, True, WHITE), (LANE_1_X, tiger1_y + PLAYER_SIZE + 5))
        screen.blit(font.render(input2, True, WHITE), (LANE_2_X, tiger2_y + PLAYER_SIZE + 5))

        if tiger1_y <= FINISH_Y and winner is None:
            winner = input1 + " Wins!"

        if tiger2_y <= FINISH_Y and winner is None:
            winner = input2 + " Wins!"

    # ================= RESULT OVERLAY =================
    if winner:

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        win_text = big_font.render(winner, True, WHITE)
        screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, int(200 * scale_y)))

        pygame.draw.rect(screen, GREEN, play_again_button)
        pygame.draw.rect(screen, BLUE, new_game_button)

        screen.blit(font.render("PLAY AGAIN", True, WHITE),
                    (play_again_button.x + 20, play_again_button.y + 10))

        screen.blit(font.render("NEW GAME", True, WHITE),
                    (new_game_button.x + 30, new_game_button.y + 10))

    pygame.display.update()
    clock.tick(60)
