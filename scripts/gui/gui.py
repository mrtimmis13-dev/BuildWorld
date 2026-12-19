from scripts.gui.inventory import *
from scripts.gui.text import *

from scripts.level.level import *
from scripts.level.blocks.block import *
from scripts.window import *

def gui_init(view):
    if view:
        inventory_draw()
        text_draw(str(get_block_name(get_block(get_mouse_pos_x(), get_mouse_pos_y()))), 10, 20)
    else:
        pass