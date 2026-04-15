import os
import time
from typing import Any

import sfml
import sfml.graphics as graphics
import sfml.window as window


def main() -> None:
    game = graphics.RenderWindow(window.VideoMode(800, 480), "SFML Starter")
    game.set_framerate_limit(60)

    player = graphics.CircleShape(22)
    player.fill_color = sfml.graphics.Color(80, 220, 180)
    player.position = (380, 220)

    speed = 4.0
    start = time.time()
    auto_exit_seconds = float(os.getenv("SFML_AUTO_EXIT_SECONDS", "0"))
    keyboard: Any = window.Keyboard

    left = getattr(keyboard, "LEFT")
    right = getattr(keyboard, "RIGHT")
    up = getattr(keyboard, "UP")
    down = getattr(keyboard, "DOWN")
    key_a = getattr(keyboard, "A")
    key_d = getattr(keyboard, "D")
    key_w = getattr(keyboard, "W")
    key_s = getattr(keyboard, "S")
    key_escape = getattr(keyboard, "ESCAPE")

    while game.is_open:
        for event in game.events:
            if isinstance(event, window.ClosedEvent):
                game.close()

        if keyboard.is_key_pressed(left) or keyboard.is_key_pressed(key_a):
            player.move((-speed, 0))
        if keyboard.is_key_pressed(right) or keyboard.is_key_pressed(key_d):
            player.move((speed, 0))
        if keyboard.is_key_pressed(up) or keyboard.is_key_pressed(key_w):
            player.move((0, -speed))
        if keyboard.is_key_pressed(down) or keyboard.is_key_pressed(key_s):
            player.move((0, speed))
        if keyboard.is_key_pressed(key_escape):
            game.close()

        game.clear(sfml.graphics.Color(20, 25, 35))
        game.draw(player)
        game.display()

        # Optional auto-exit for CI/non-interactive runs.
        if auto_exit_seconds > 0 and (time.time() - start > auto_exit_seconds):
            game.close()

    print("Starter game loop ran successfully")


if __name__ == "__main__":
    main()
