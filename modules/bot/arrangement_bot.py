import random
from ..settings import * 
from ..ships import * 
from ..find_index import *

def arrangement_bot():
    for ship in ships_p2:
        while True:
            index_x = random.randint(0, 9)
            index_y = random.randint(0, 9)
            rotate = random.choice([0, 90, 180, 270])
            list_index = find_list_index(index_x, index_y, rotate, ship.size)
            end_index_x, end_index_y = list_index[-1]
            if 0 <= end_index_x <= 9 and 0 <= end_index_y <= 9:
                can_paste = True
                for paste_x, paste_y in list_index:
                    if cells_p2[paste_y][paste_x] != "n":
                        can_paste = False
                        break
                if can_paste: 
                    ship.x = index_x * SIZE - N//2 * SIZE
                    ship.y = index_y * -SIZE + N//2 * SIZE
                    ship.rotate = rotate
                    for save_x, save_y in list_index:
                        cells_p2[save_y][save_x] = ship.size
                        for around_x, around_y in find_index_around(save_x, save_y):
                            if 0<= around_x <= 9 and 0 <= around_y <= 9:
                                if cells_p2[around_y][around_x] == "n":
                                    cells_p2[around_y][around_x] = "x"
                    ship.save = True
                    break



