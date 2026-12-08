import pygame
import sys
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, SNAKE_SPEED, BG_COLOR, FOOD_COLOR

def generate_random_food_position():
    # Вычисляем максимальное количество ячеек по горизонтали и вертикали
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE

    # Генерируем случайный индекс ячейки и переводим в пиксели
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE

    return (food_x, food_y)

class Game:
    def __init__(self):
        """Инициализация окна Pygame и генерация случайной позиции еды"""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка (Snake) - Генератор случайных координат еды")
        self.clock = pygame.time.Clock()
        self.running = True

        # Генерируем координаты еды при старте и выводим в консоль (по заданию п. 3)
        self.food_pos = generate_random_food_position()
        print(f"[INFO] Сгенерированы случайные координаты еды (x, y): {self.food_pos}")

    def run(self):
        """Главный игровой цикл"""
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # Заливка фона
            self.screen.fill(BG_COLOR)

            # Отрисовка еды по случайным координатам
            pygame.draw.rect(
                self.screen,
                FOOD_COLOR,
                (self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE)
            )

            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()