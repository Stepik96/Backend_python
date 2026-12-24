from random import choice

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

# Скорость движения змейки:
SPEED = 20


CENTER = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
ALL_CELLS = frozenset(
    (x, y)
    for x in range(0, SCREEN_WIDTH, GRID_SIZE)
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
)
DIRECTIONS = {
    pygame.K_UP: UP, pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT, pygame.K_RIGHT: RIGHT,
}
TURNS = {
    (key, old): new
    for key, new in DIRECTIONS.items()
    for old in DIRECTIONS.values()
    if old[0] * new[0] + old[1] * new[1] == 0
}

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()


class GameObject:
    """Общий вид и начальная позиция объектов на поле."""

    def __init__(self, body_color=BOARD_BACKGROUND_COLOR):
        self.body_color = body_color
        self.position = CENTER

    def draw(self):
        """Определить отрисовку в классе конкретного объекта."""

    def draw_cell(self, position):
        """Закрасить клетку и обвести её рамкой."""
        rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Яблоко на свободной клетке."""

    def __init__(self, occupied=(CENTER,)):
        super().__init__(APPLE_COLOR)
        self.randomize_position(occupied)

    def randomize_position(self, occupied=()):
        """Выбрать свободную клетку или убрать яблоко при победе."""
        free = ALL_CELLS.difference(occupied)
        self.position = choice(tuple(free)) if free else None

    def draw(self):
        """Показать яблоко, если для него есть место."""
        if self.position is not None:
            self.draw_cell(self.position)


class Snake(GameObject):
    """Змейка с упорядоченным списком сегментов от головы до хвоста."""

    def __init__(self):
        super().__init__(SNAKE_COLOR)
        self.reset(RIGHT)

    def reset(self, direction=None):
        """Начать раунд в центре поля."""
        self.position = CENTER
        self.positions = [CENTER]
        self.length = 1
        self.direction = direction or choice(tuple(DIRECTIONS.values()))
        self.next_direction = None
        self.last = None

    def get_head_position(self):
        """Вернуть координаты головы."""
        return self.positions[0]

    def update_direction(self):
        """Применить поворот перед очередным шагом."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self, apple_position=None):
        """Сделать шаг и сохранить хвост при попадании на яблоко."""
        x, y = self.get_head_position()
        dx, dy = self.direction
        self.position = (
            (x + dx * GRID_SIZE) % SCREEN_WIDTH,
            (y + dy * GRID_SIZE) % SCREEN_HEIGHT,
        )
        self.positions.insert(0, self.position)
        if self.position == apple_position:
            self.length += 1
        self.last = None
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def draw(self):
        """Стереть прежний хвост и нарисовать новую голову."""
        if self.last is not None:
            screen.fill(BOARD_BACKGROUND_COLOR, (*self.last, GRID_SIZE,
                                                 GRID_SIZE))
        self.draw_cell(self.get_head_position())


def handle_keys(game_object):
    """Обработать выход и разрешить только перпендикулярные повороты."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            turn = TURNS.get((event.key, game_object.direction))
            if turn:
                game_object.next_direction = turn


def advance(snake, apple):
    """Обновить раунд и сообщить, нужно ли очистить поле."""
    snake.update_direction()
    snake.move(apple.position)
    head = snake.get_head_position()
    if snake.length >= 5 and head in snake.positions[1:]:
        snake.reset()
        if apple.position == CENTER:
            apple.randomize_position(snake.positions)
        return True
    if head == apple.position:
        apple.randomize_position(snake.positions)
    return False


def main():
    """Запустить игру и вести рекорд до закрытия окна."""
    pygame.init()
    snake = Snake()
    apple = Apple(snake.positions)
    record = snake.length
    screen.fill(BOARD_BACKGROUND_COLOR)
    while True:
        handle_keys(snake)
        if apple.position is not None and advance(snake, apple):
            screen.fill(BOARD_BACKGROUND_COLOR)
        record = max(record, snake.length)
        title = 'Победа!' if apple.position is None else 'Змейка'
        pygame.display.set_caption(
            f'{title} | Длина {snake.length} | Рекорд {record}'
        )
        snake.draw()
        apple.draw()
        pygame.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
