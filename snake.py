# Import Packages
import pygame as pg
from random import randrange, randint  #random.randrange()

# Window Creation
WINDOW = 800
TILE_SIZE = 50
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE)
screen = pg.display.set_mode([WINDOW] * 2)
clock = pg.time.Clock()

# Snake Creation
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]
snake = pg.rect.Rect([0, 0, TILE_SIZE - 2, TILE_SIZE - 2])
snake.center = get_random_position()
length = 1
segments = [snake.copy()]
# When the game start the snake does not move
snake_dir = (0, 0)
time, time_step = 0, 110
# Food
food = snake.copy()
food.center = get_random_position()
current_color = 'red'
# Prevent the snake from moving in opposite direction
dirs = {pg.K_w: 1, pg.K_a: 1, pg.K_s: 1, pg.K_d: 1}

# Create a function to update the color of the fruit
def get_random_rgb():
    # returns a tuple like (120, 45, 230)
    return (randint(0, 255), 
            randint(0, 255), 
            randint(0, 255))

while True:
    for event in pg.event.get(): # for every time something happens in the game
        if event.type == pg.QUIT: # Create a check for when the game ends
            exit()
        # When a key is pressed, start movement
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_w and dirs[pg.K_w]:
                snake_dir = (0, -TILE_SIZE)
                dirs = {pg.K_w: 1, pg.K_a: 1, pg.K_s: 0, pg.K_d: 1}
            if event.key == pg.K_s and dirs[pg.K_s]:
                snake_dir = (0, TILE_SIZE)
                dirs = {pg.K_w: 0, pg.K_a: 1, pg.K_s: 1, pg.K_d: 1}
            if event.key == pg.K_a and dirs[pg.K_a]:
                snake_dir = (-TILE_SIZE, 0)
                dirs = {pg.K_w: 1, pg.K_a: 1, pg.K_s: 1, pg.K_d: 0}
            if event.key == pg.K_d and dirs[pg.K_d]:
                snake_dir = (TILE_SIZE, 0)
                dirs = {pg.K_w: 1, pg.K_a: 0, pg.K_s: 1, pg.K_d: 1}
    screen.fill('black')

    # Check border
    # selfeating
    self_eating = pg.Rect.collidelist(snake, segments[:-1]) != -1
    if snake.left < 0 or snake.right > WINDOW or snake.top < 0 or snake.bottom > WINDOW or self_eating:
        snake.center, food.center = get_random_position(), get_random_position()
        length, snake_dir = 1, (0, 0)
        segments = [snake.copy()]
    # Check food
    if snake.center == food.center:
        current_color = get_random_rgb()
        food.center = get_random_position()
        length += 1

    # Draw food
    pg.draw.rect(screen, current_color, food)
    # Draw Snake
    [pg.draw.rect(screen, 'green', segment) for segment in segments]
    """for segment in segments:
            pg.draw.rect(screen, 'green', segment)"""
    # Move snake **
    # Slow down speed
    time_now = pg.time.get_ticks()
    if time_now - time > time_step:
        time = time_now
        snake.move_ip(snake_dir) # Move in place function
        segments.append(snake.copy())
        segments = segments[-length:]
    pg.display.flip()
    clock.tick(60)