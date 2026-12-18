
from level_gen import *
from level import *
from cursor import *
from inventory import *
from scripts.gui import gui_init
from text import *
from sound import *

def main():

    pygame.mixer.pre_init(44100, -16, 2, 512)  # меньше задержка звука [0.6.2]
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

        gui_init(gui_draw)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_world()
                running = False
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    save_world()
                    running = False
                    pygame.quit()
                if event.key == pygame.K_1:
                    set_slot(1)
                elif event.key == pygame.K_2:
                    set_slot(2)
                elif event.key == pygame.K_3:
                    set_slot(3)
                elif event.key == pygame.K_4:
                    set_slot(4)
                elif event.key == pygame.K_5:
                    set_slot(5)
                elif event.key == pygame.K_6:
                    set_slot(6)
                elif event.key == pygame.K_F1:
                    gui_draw = not gui_draw

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if get_block(get_mouse_pos_x(), get_mouse_pos_y()) == 0  and get_slot() != 0:
                        set_block(get_mouse_pos_x(), get_mouse_pos_y(), get_slot())
                        play_sound("Mix.wav")
                elif event.button == 3:
                    if get_block(get_mouse_pos_x(), get_mouse_pos_y()) != 0:
                        set_block(get_mouse_pos_x(), get_mouse_pos_y(), 0)
                        play_sound("Mix.wav")
                elif event.button == 2:
                    if get_block(get_mouse_pos_x(), get_mouse_pos_y()) != 0:
                        set_slot(int(get_block(get_mouse_pos_x(), get_mouse_pos_y())))


if __name__ == "__main__":
    main()