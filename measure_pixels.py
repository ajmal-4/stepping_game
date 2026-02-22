import pygame
import sys

pygame.init()

# ---------------- SETTINGS ----------------
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Track Coordinate Finder")

clock = pygame.time.Clock()

# ---------------- LOAD TRACK ----------------
track = pygame.image.load("assets/track.png")
track = pygame.transform.scale(track, (WIDTH, HEIGHT))

font = pygame.font.SysFont(None, 28)

# Example values (you will tune these)
START_Y = HEIGHT - 140
FINISH_Y = 110

# ---------------- MAIN LOOP ----------------
while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.blit(track, (0, 0))

    # 🖱️ Get mouse position
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # 🔴 Draw crosshair pointer
    pygame.draw.line(screen, (255, 0, 0), (mouse_x - 10, mouse_y), (mouse_x + 10, mouse_y), 2)
    pygame.draw.line(screen, (255, 0, 0), (mouse_x, mouse_y - 10), (mouse_x, mouse_y + 10), 2)

    # 🟢 Show coordinates
    coord_text = font.render(f"X: {mouse_x}  Y: {mouse_y}", True, (255, 255, 255))
    screen.blit(coord_text, (10, 10))

    # 🔴 Current START line
    pygame.draw.line(screen, (255, 0, 0), (0, START_Y), (WIDTH, START_Y), 2)

    # 🟢 Current FINISH line
    pygame.draw.line(screen, (0, 255, 0), (0, FINISH_Y), (WIDTH, FINISH_Y), 2)

    pygame.display.update()
    clock.tick(60)
