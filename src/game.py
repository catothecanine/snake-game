import pygame
import sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_SPEED, BG_COLOR

class Game:
    def __init__(self):
        """Инициализация окна Pygame и базовых параметров игры"""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка (Snake) - Базовая структура")
        self.clock = pygame.time.Clock()
        self.running = True

    def run(self):
        """Главный игровой цикл (без логики игры)"""
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill(BG_COLOR)
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()