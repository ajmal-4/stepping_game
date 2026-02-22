import pygame
import sys

pygame.init()

# ---------------- SETTINGS ----------------
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tiger Race")

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 80)

WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
GREEN = (0, 200, 0)
BLUE = (0, 120, 255)
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
RED = (255, 0, 0)

clock = pygame.time.Clock()

# ---------------- GAME STATE ----------------
game_state = "menu"

# ---------------- INPUT BOXES ----------------
input1 = ""
input2 = ""
active_box = None

box1 = pygame.Rect(150, 200, 200, 50)
box2 = pygame.Rect(150, 300, 200, 50)
start_button = pygame.Rect(180, 400, 140, 50)

# ---------------- RESULT BUTTONS ----------------
play_again_button = pygame.Rect(150, 380, 200, 60)
new_game_button = pygame.Rect(150, 460, 200, 60)

# ---------------- COUNTDOWN ----------------
countdown_start = 0

# ---------------- GAME OBJECTS ----------------
def reset_positions():
    global tiger1_y, tiger2_y, winner
    tiger1_y = HEIGHT - 80
    tiger2_y = HEIGHT - 80
    winner = None

tiger1_x, tiger2_x = 150, 300
reset_positions()

finish_y = 50
speed = 20
winner = None

# ---------------- MAIN LOOP ----------------
while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ================= MENU EVENTS =================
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

        # ================= GAME EVENTS =================
        elif game_state == "game" and winner is None:

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    tiger1_y -= speed
                if event.key == pygame.K_l:
                    tiger2_y -= speed

        # ================= RESULT EVENTS =================
        elif game_state == "result":

            if event.type == pygame.MOUSEBUTTONDOWN:

                # PLAY AGAIN → same names
                if play_again_button.collidepoint(event.pos):
                    reset_positions()
                    game_state = "countdown"
                    countdown_start = pygame.time.get_ticks()

                # NEW GAME → clear names → back to menu
                if new_game_button.collidepoint(event.pos):
                    input1 = ""
                    input2 = ""
                    active_box = None
                    reset_positions()
                    game_state = "menu"

    # ================= MENU DRAW =================
    if game_state == "menu":

        title = font.render("Enter Player Names", True, BLACK)
        screen.blit(title, (130, 120))

        pygame.draw.rect(screen, GRAY, box1)
        pygame.draw.rect(screen, GRAY, box2)

        txt1 = font.render(input1, True, BLACK)
        txt2 = font.render(input2, True, BLACK)

        screen.blit(txt1, (box1.x + 10, box1.y + 10))
        screen.blit(txt2, (box2.x + 10, box2.y + 10))

        pygame.draw.rect(screen, GREEN, start_button)
        start_txt = font.render("START", True, WHITE)
        screen.blit(start_txt, (start_button.x + 25, start_button.y + 10))

    # ================= COUNTDOWN DRAW =================
    elif game_state == "countdown":

        current_time = pygame.time.get_ticks()
        seconds = (current_time - countdown_start) // 1000
        remaining = 3 - seconds

        if remaining > 0:
            text = big_font.render(str(remaining), True, BLACK)
            screen.blit(text, (WIDTH // 2 - 20, HEIGHT // 2 - 50))
        else:
            go_text = big_font.render("GO!", True, GREEN)
            screen.blit(go_text, (WIDTH // 2 - 80, HEIGHT // 2 - 50))

        if seconds > 3:
            game_state = "game"

    # ================= GAME DRAW =================
    elif game_state == "game":

        pygame.draw.rect(screen, GREEN, (0, finish_y, WIDTH, 10))

        pygame.draw.rect(screen, ORANGE, (tiger1_x, tiger1_y, 50, 50))
        pygame.draw.rect(screen, BLACK, (tiger2_x, tiger2_y, 50, 50))

        name1 = font.render(input1, True, BLACK)
        name2 = font.render(input2, True, BLACK)

        screen.blit(name1, (tiger1_x - 20, tiger1_y + 60))
        screen.blit(name2, (tiger2_x - 20, tiger2_y + 60))

        if tiger1_y <= finish_y:
            winner = input1 + " Wins!"
            game_state = "result"

        if tiger2_y <= finish_y:
            winner = input2 + " Wins!"
            game_state = "result"

    # ================= RESULT SCREEN =================
    elif game_state == "result":

        win_text = big_font.render(winner, True, RED)
        screen.blit(win_text, (80, 200))

        pygame.draw.rect(screen, GREEN, play_again_button)
        play_txt = font.render("PLAY AGAIN", True, WHITE)
        screen.blit(play_txt, (play_again_button.x + 25, play_again_button.y + 15))

        pygame.draw.rect(screen, BLUE, new_game_button)
        new_txt = font.render("NEW GAME", True, WHITE)
        screen.blit(new_txt, (new_game_button.x + 35, new_game_button.y + 15))

    pygame.display.update()
    clock.tick(60)
