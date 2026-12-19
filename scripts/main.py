from scripts.gui.cursor import *
from scripts.gui.gui import *
from scripts.controller.contoller import *
from scripts.gui.inventory import *
from scripts.level.level_gen import *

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