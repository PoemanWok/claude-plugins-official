import pygame
import sys

WIDTH, HEIGHT = 800, 600
FPS = 60

BALL_RADIUS = 30
BALL_COLOR = (255, 80, 80)
BG_COLOR = (20, 20, 40)
TRAIL_COLOR = (255, 80, 80, 60)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bouncing Ball")
    clock = pygame.time.Clock()

    x, y = WIDTH // 2, HEIGHT // 2
    vx, vy = 5, 4
    trail = []

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

        x += vx
        y += vy

        if x - BALL_RADIUS <= 0:
            x = BALL_RADIUS
            vx = abs(vx)
        elif x + BALL_RADIUS >= WIDTH:
            x = WIDTH - BALL_RADIUS
            vx = -abs(vx)

        if y - BALL_RADIUS <= 0:
            y = BALL_RADIUS
            vy = abs(vy)
        elif y + BALL_RADIUS >= HEIGHT:
            y = HEIGHT - BALL_RADIUS
            vy = -abs(vy)

        trail.append((x, y))
        if len(trail) > 30:
            trail.pop(0)

        screen.fill(BG_COLOR)

        for i, (tx, ty) in enumerate(trail):
            alpha = int(255 * (i / len(trail)) * 0.4)
            radius = int(BALL_RADIUS * (i / len(trail)) * 0.8)
            if radius > 0:
                surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(surf, (*BALL_COLOR, alpha), (radius, radius), radius)
                screen.blit(surf, (tx - radius, ty - radius))

        pygame.draw.circle(screen, BALL_COLOR, (int(x), int(y)), BALL_RADIUS)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
