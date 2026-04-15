import time
import sfml
import sfml.graphics as graphics
import sfml.window as window


def main() -> None:
    # Open a tiny window briefly to confirm runtime + rendering pipeline works.
    win = graphics.RenderWindow(window.VideoMode(640, 360), "SFML Smoke Test")
    win.set_framerate_limit(60)

    start = time.time()
    while win.is_open and (time.time() - start) < 1.5:
        for event in win.events:
            if isinstance(event, window.ClosedEvent):
                win.close()

        win.clear(sfml.graphics.Color(25, 30, 40))
        win.display()

    win.close()
    print("SFML smoke test passed")


if __name__ == "__main__":
    main()
