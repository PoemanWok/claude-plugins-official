import pygame
import sys

# iPhone 17 Pro Max logical resolution (portrait, 3x scale): 440x956
# Wrapped in a phone frame with 20px bezel on each side
BEZEL = 20
NOTCH_H = 44       # Dynamic Island area height
HOME_H = 30        # home indicator area height

PHONE_W, PHONE_H = 440, 956
WIN_W = PHONE_W + BEZEL * 2
WIN_H = PHONE_H + BEZEL * 2

# Ball is confined to the screen interior below the notch / above home bar
PLAY_X0 = BEZEL
PLAY_Y0 = BEZEL + NOTCH_H
PLAY_X1 = BEZEL + PHONE_W
PLAY_Y1 = BEZEL + PHONE_H - HOME_H

FPS = 60
BALL_RADIUS = 22
BALL_COLOR = (255, 80, 80)
BG_COLOR = (20, 20, 40)
FRAME_COLOR = (45, 45, 48)       # titanium-like phone body
SCREEN_BG = (10, 10, 25)
NOTCH_COLOR = (10, 10, 10)
HOME_BAR_COLOR = (160, 160, 165)

def draw_phone_frame(surface):
    # Phone body
    pygame.draw.rect(surface, FRAME_COLOR, (0, 0, WIN_W, WIN_H), border_radius=54)
    # Screen area
    pygame.draw.rect(surface, SCREEN_BG,
                     (BEZEL, BEZEL, PHONE_W, PHONE_H), border_radius=44)
    # Dynamic Island (pill-shaped notch)
    island_w, island_h = 120, 34
    island_x = BEZEL + (PHONE_W - island_w) // 2
    island_y = BEZEL + 10
    pygame.draw.rect(surface, NOTCH_COLOR,
                     (island_x, island_y, island_w, island_h), border_radius=17)
    # Home indicator bar
    bar_w, bar_h = 130, 5
    bar_x = BEZEL + (PHONE_W - bar_w) // 2
    bar_y = BEZEL + PHONE_H - HOME_H + (HOME_H - bar_h) // 2
    pygame.draw.rect(surface, HOME_BAR_COLOR,
                     (bar_x, bar_y, bar_w, bar_h), border_radius=3)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("Bouncing Ball — iPhone 17 Pro Max")
    clock = pygame.time.Clock()

    x = float((PLAY_X0 + PLAY_X1) // 2)
    y = float((PLAY_Y0 + PLAY_Y1) // 2)
    vx, vy = 5, 4
    trail = []

    # Pre-render static frame onto a surface so we only redraw it once per frame
    frame_surf = pygame.Surface((WIN_W, WIN_H), pygame.SRCALPHA)
    frame_surf.fill((0, 0, 0, 0))
    draw_phone_frame(frame_surf)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

        x += vx
        y += vy

        if x - BALL_RADIUS <= PLAY_X0:
            x = PLAY_X0 + BALL_RADIUS
            vx = abs(vx)
        elif x + BALL_RADIUS >= PLAY_X1:
            x = PLAY_X1 - BALL_RADIUS
            vx = -abs(vx)

        if y - BALL_RADIUS <= PLAY_Y0:
            y = PLAY_Y0 + BALL_RADIUS
            vy = abs(vy)
        elif y + BALL_RADIUS >= PLAY_Y1:
            y = PLAY_Y1 - BALL_RADIUS
            vy = -abs(vy)

        trail.append((x, y))
        if len(trail) > 30:
            trail.pop(0)

        screen.fill((0, 0, 0))
        # Screen background inside phone
        pygame.draw.rect(screen, SCREEN_BG,
                         (BEZEL, BEZEL, PHONE_W, PHONE_H), border_radius=44)

        # Trail
        for i, (tx, ty) in enumerate(trail):
            alpha = int(255 * (i / len(trail)) * 0.4)
            radius = int(BALL_RADIUS * (i / len(trail)) * 0.8)
            if radius > 0:
                surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(surf, (*BALL_COLOR, alpha), (radius, radius), radius)
                screen.blit(surf, (int(tx) - radius, int(ty) - radius))

        pygame.draw.circle(screen, BALL_COLOR, (int(x), int(y)), BALL_RADIUS)

        # Phone frame drawn on top so ball can't escape visually
        screen.blit(frame_surf, (0, 0))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
