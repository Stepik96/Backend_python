import pytest


@pytest.mark.parametrize('start,direction,end', [
    ((0, 0), (-1, 0), (620, 0)),
    ((620, 0), (1, 0), (0, 0)),
    ((0, 0), (0, -1), (0, 460)),
    ((0, 460), (0, 1), (0, 0)),
])
def test_wrap(snake, start, direction, end):
    snake.positions = [start]
    snake.direction = direction
    snake.move()
    assert snake.positions == [end]


def test_growth(_the_snake, snake, apple):
    apple.position = (340, 240)
    assert not _the_snake.advance(snake, apple)
    assert snake.positions == [(340, 240), (320, 240)]
    assert snake.length == 2
    assert apple.position not in snake.positions


def test_collision(_the_snake, snake, apple):
    snake.positions = [(0, 0), (0, 20), (20, 20), (20, 0), (40, 0)]
    snake.length = len(snake.positions)
    apple.position = _the_snake.CENTER
    assert _the_snake.advance(snake, apple)
    assert snake.positions == [_the_snake.CENTER]
    assert snake.length == 1
    assert apple.position not in snake.positions


def test_last_cell(_the_snake, apple):
    apple.randomize_position(_the_snake.ALL_CELLS - {(0, 0)})
    assert apple.position == (0, 0)
    apple.randomize_position(_the_snake.ALL_CELLS)
    assert apple.position is None


def test_turns(_the_snake, snake):
    game = _the_snake
    assert (game.pygame.K_LEFT, snake.direction) not in game.TURNS
    assert game.TURNS[game.pygame.K_UP, snake.direction] == game.UP
