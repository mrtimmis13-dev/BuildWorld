
from level_gen import *
from cursor import *
from gui import gui_init
from contoller import *

def main():

    pygame.init()

    register_blocks()

    set_window("BuildWorld","icon.png")

    generate_level()
    inventory_init()

    running = True
    gui_draw = True

    set_slot(1)

    while running:

        screen.fill((120, 165, 207))
        generate()
        cursor()
        controller()

        gui_init(gui_draw)

        pygame.display.update()

if __name__ == "__main__":
    main()