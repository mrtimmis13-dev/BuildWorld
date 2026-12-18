from inventory import *
from text import *

def gui_init(view):
    if view:
        inventory_draw()
        text_draw(str(get_block_name(get_block(get_mouse_pos_x(), get_mouse_pos_y()))), 10, 20)
    else:
        pass