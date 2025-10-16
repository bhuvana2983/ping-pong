import pygame
from game.game_engine import GameEngine

pygame.init()
pygame.mixer.init()  # Initialize mixer for MP3

# Screen
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    # Show replay menu at the very start
    engine.replay_menu(SCREEN)

    running = True
    while running:
        SCREEN.fill((0,0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

        # Check game over
        if engine.check_game_over(SCREEN):
            engine.replay_menu(SCREEN)  # Ask again after game over

    pygame.quit()

if __name__ == "__main__":
    main()
