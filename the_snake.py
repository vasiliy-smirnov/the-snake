"""Game Snake."""

import time
from random import randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Stone color
STONE_COLOR = (100, 100, 100)

# Скорость движения змейки:
SPEED = 4

# Apple appearance timer
APPLE_TIMER = randint(SCREEN_HEIGHT, SCREEN_WIDTH) * GRID_SIZE

# Start point position
START_POSITION = (
    randint(0, GRID_WIDTH - 1) * GRID_SIZE,
    randint(0, GRID_HEIGHT - 1) * GRID_SIZE)

# Настройка Pygame:
pygame.init()

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Snake')

# Настройка времени:
clock = pygame.time.Clock()


class GameObject:
    """Base class for apple, snake actions."""

    # Added to neutralize forced changes
    position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    def __init__(self, surface=None, body_color=BOARD_BACKGROUND_COLOR):
        """Initialize the subclass."""
        self.surface = surface
        self.body_color = body_color

    def draw(self):
        """Color background."""
        self.surface.fill(self.body_color)

    def draw_grid(self):
        """Draw grid lines."""
        for x in range(0, SCREEN_WIDTH + 1, GRID_SIZE):
            pygame.draw.line(
                self.surface,
                BORDER_COLOR, (x, 0),
                (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT + 1, GRID_SIZE):
            pygame.draw.line(
                self.surface,
                BORDER_COLOR, (0, y),
                (SCREEN_WIDTH, y))

    def move(self):
        """Implement placeholder."""
        pass

    def check_border(self):
        """Implement placeholder."""
        pass


class Apple(GameObject):
    """Appearance apple class."""

    def __init__(self, surface=None, body_color=APPLE_COLOR):
        """Initialize apple class."""
        super().__init__(surface, body_color)

    def randomize_position(self, snake, stone):
        """Spawn apple random."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
            if self.position not in snake.positions \
                    and self.position != stone.position:
                return self.position

    # Метод draw класса Apple
    def draw(self):
        """Draw apple."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(self.surface, self.body_color, rect)
        pygame.draw.rect(self.surface, BORDER_COLOR, rect, 1)


class Stone(GameObject):
    """Stone reduce snake length."""

    def __init__(self, surface=None, body_color=STONE_COLOR):
        """Initialize stone class."""
        super().__init__(surface, body_color)

    def randomize_position(self, snake, apple):
        """Spawn stone random."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                randint(0, GRID_HEIGHT - 1) * GRID_SIZE)
            if self.position not in snake.positions \
                    and self.position != apple.position:
                return self.position

    def draw(self):
        """Draw stone."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(self.surface, self.body_color, rect)
        pygame.draw.rect(self.surface, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """Movement snake class."""

    def __init__(self, surface=None, body_color=SNAKE_COLOR):
        """Initialize snake class."""
        super().__init__(surface, body_color)

        self.length = 1
        self.positions = [START_POSITION]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def reset(self):
        """Reset snake to initial state."""
        self.length = 1
        self.positions = [START_POSITION]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        """Calculate snake head position."""
        return self.positions[0]

    # Метод обновления направления после нажатия на кнопку
    def update_direction(self):
        """Change snake head direction to next step."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def snake_ate_apple(self, apple):
        """Snake eat apple logic."""
        if self.get_head_position() == apple.position:
            self.length += 1
            return True
        return False

    def snake_ate_stone(self, stone, apple):
        """Snake not eat stone."""
        if self.get_head_position() == stone.position:
            if self.length > 1:
                self.length -= 1
                self.positions.pop(-1)
            else:
                stone.randomize_position(self, apple)
                self.reset()
            stone.randomize_position(self, apple)

    def move(self):
        """Calculate snake movement."""
        x, y = self.get_head_position()
        x_1, y_1 = self.direction

        result = (x + x_1 * GRID_SIZE, y + y_1 * GRID_SIZE)
        self.positions.insert(0, result)
        if len(self.positions) > self.length + 1:
            self.last = self.positions[-1]
            self.positions.pop(-1)
        return self.positions

    def check_border(self):
        """Wrap head to the opposite side of the field."""
        x, y = self.get_head_position()
        x = x % SCREEN_WIDTH
        y = y % SCREEN_HEIGHT
        self.positions[0] = (x, y)

    def snake_tail_colision(self, apple, stone):
        """Snake eat snake."""
        if self.get_head_position() in self.positions[1:-1]:
            time.sleep(1)

            apple.randomize_position(self, stone)
            stone.randomize_position(self, apple)
            self.reset()

    # Метод draw класса Snake
    def draw(self):
        """Draw snake head and body."""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(self.surface, self.body_color, rect)
            pygame.draw.rect(self.surface, BORDER_COLOR, rect, 1)

        # Отрисовка головы змейки
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(self.surface, self.body_color, head_rect)
        pygame.draw.rect(self.surface, BORDER_COLOR, head_rect, 1)

        # Затирание последнего сегмента
        if self.last:
            pygame.draw.rect(
                self.surface,
                BOARD_BACKGROUND_COLOR,
                head_rect, 1)


# Функция обработки действий пользователя
def handle_keys(game_object):
    """Keyboard keys direction."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Initialize Pygame."""

    # Initilize background color
    background_color = GameObject(screen)

    # Initilize snake
    snake = Snake(screen)

    # Initilize apple
    apple = Apple(screen)

    # Initilize Stone
    stone = Stone(screen)

    # Apple and Stone positions
    apple.randomize_position(snake, stone)
    stone.randomize_position(snake, apple)
    last_spawn = pygame.time.get_ticks()

    running = True
    while running:
        background_color.draw()
        background_color.draw_grid()
        apple.draw()
        stone.draw()
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        snake.check_border()
        snake.snake_tail_colision(apple, stone)
        snake.snake_ate_stone(stone, apple)
        if snake.snake_ate_apple(apple) or \
            pygame.time.get_ticks() - last_spawn \
                >= APPLE_TIMER:
            apple.randomize_position(snake, stone)
            last_spawn = pygame.time.get_ticks()
        snake.draw()
        pygame.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
