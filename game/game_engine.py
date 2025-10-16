import pygame
from .ball import Ball
from .paddle import Paddle

class GameEngine:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        # Paddles
        self.player = Paddle(50, screen_height//2 - 50, 10, 100)
        self.ai = Paddle(screen_width - 60, screen_height//2 - 50, 10, 100)

        # Ball
        self.ball = Ball(screen_width//2 - 10, screen_height//2 - 10, 20, 20, screen_width, screen_height)

        # Scores
        self.player_score = 0
        self.ai_score = 0
        self.winning_score = 5  # Default

        # Font
        self.font = pygame.font.Font(None, 50)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.player.move(-self.player.speed, self.screen_height)
        if keys[pygame.K_DOWN]:
            self.player.move(self.player.speed, self.screen_height)

    def update(self):
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)
        self.ai.auto_track(self.ball, self.screen_height)

        # Score update
        if self.ball.x < 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x > self.screen_width:
            self.player_score += 1
            self.ball.reset()

    def render(self, screen):
        # Draw paddles
        pygame.draw.rect(screen, (255,255,255), self.player.rect())
        pygame.draw.rect(screen, (255,255,255), self.ai.rect())

        # Draw ball
        pygame.draw.rect(screen, (255,255,255), self.ball.rect())

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, (255,255,255))
        ai_text = self.font.render(str(self.ai_score), True, (255,255,255))
        screen.blit(player_text, (self.screen_width//4, 20))
        screen.blit(ai_text, (self.screen_width*3//4, 20))

    def check_game_over(self, screen):
        if self.player_score >= self.winning_score:
            self.show_game_over(screen, "Player Wins!")
            return True
        elif self.ai_score >= self.winning_score:
            self.show_game_over(screen, "AI Wins!")
            return True
        return False

    def show_game_over(self, screen, message):
        screen.fill((0,0,0))
        text = self.font.render(message, True, (255,255,255))
        screen.blit(text, (self.screen_width//2 - text.get_width()//2, self.screen_height//2 - text.get_height()//2))
        pygame.display.flip()
        pygame.time.delay(2000)  # 2 second pause

    def replay_menu(self, screen):
        # Display options
        screen.fill((0,0,0))
        menu_font = pygame.font.Font(None, 40)
        menu_texts = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]
        for i, t in enumerate(menu_texts):
            text = menu_font.render(t, True, (255,255,255))
            screen.blit(text, (self.screen_width//2 - text.get_width()//2, 150 + i*50))
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.winning_score = 2
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.winning_score = 3
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.winning_score = 4
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()

        # Reset scores and ball
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
