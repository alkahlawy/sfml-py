import random
import time
from typing import Any

import sfml.graphics as graphics
import sfml.window as window

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FOOD_RADIUS = 15
PLAYER_MOVE_SPEED = 7
INITIAL_FOOD_SPEED = 3.0
FOOD_SPEED_STEP = 0.5


def respawn_food(food: graphics.CircleShape) -> None:
    food.position = (random.randint(0, WINDOW_WIDTH - FOOD_RADIUS * 2), 0)


def has_collision(food: graphics.CircleShape, player: graphics.RectangleShape) -> bool:
    # In this binding, intersects() returns a tuple (left, top, width, height), not a bool.
    intersection = food.global_bounds.intersects(player.global_bounds)
    if hasattr(intersection, "width") and hasattr(intersection, "height"):
        return intersection.width > 0 and intersection.height > 0
    if isinstance(intersection, tuple) and len(intersection) >= 4:
        return intersection[2] > 0 and intersection[3] > 0
    return bool(intersection)


def main():
    random.seed(time.time())

    game = graphics.RenderWindow(window.VideoMode(WINDOW_WIDTH, WINDOW_HEIGHT), "Food Game")
    game.set_framerate_limit(60)

    player = graphics.RectangleShape()
    player.size = (120, 20)
    player.fill_color = graphics.Color.BLUE
    player.position = (340, 550)

    food = graphics.CircleShape(FOOD_RADIUS)
    food.fill_color = graphics.Color.RED
    respawn_food(food)

    speed = INITIAL_FOOD_SPEED
    score = 0
    miss = 0
    font_path = "D:\\Kahlawy\\Collage\\multimedia\\Projects\\labThreeProjectSolution\\labProject\\assets\\fonts\\arial.ttf"
    text = None
    try:
        font = graphics.Font.from_file(font_path)
        text = graphics.Text(font, "", 24)
        text.fill_color = graphics.Color.WHITE
        text.position = (10, 10)
    except Exception:
        print("Warning: font not found. Running without on-screen text.")

    keyboard: Any = window.Keyboard
    left = getattr(keyboard, "LEFT")
    right = getattr(keyboard, "RIGHT")
    key_escape = getattr(keyboard, "ESCAPE")

    while game.is_open:
        for event in game.events:
            if isinstance(event, window.ClosedEvent):
                game.close()

        if keyboard.is_key_pressed(left):
            player.move((-PLAYER_MOVE_SPEED, 0))

        if keyboard.is_key_pressed(right):
            player.move((PLAYER_MOVE_SPEED, 0))

        if keyboard.is_key_pressed(key_escape):
            game.close()

        # Keep player inside the window horizontally.
        if player.position.x < 0:
            player.position = (0, player.position.y)
        elif player.position.x > WINDOW_WIDTH - player.size.x:
            player.position = (WINDOW_WIDTH - player.size.x, player.position.y)

        # Move food strictly on Y axis to guarantee downward motion.
        food.position = (food.position.x, food.position.y + speed)

        if has_collision(food, player):
            score += 1
            speed += FOOD_SPEED_STEP
            respawn_food(food)

        if food.position.y > WINDOW_HEIGHT:
            miss += 1
            respawn_food(food)

        if miss >= 5:
            print("=======================")
            print(f"Game Over! Score: {score}")
            print("=======================")
            game.close()

        if text is not None:
            text.string = f"Score: {score}   Miss: {miss}/5"

        game.clear(graphics.Color(30, 30, 30))
        game.draw(player)
        game.draw(food)
        if text is not None:
            game.draw(text)
        game.display()

if __name__ == "__main__":
    main()