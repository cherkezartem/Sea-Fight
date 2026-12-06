import random
from ..settings import * 
from ..ships import * 
from ..fight import * 

def shoot():
    while player_turn[0] == 0 and game_phase[0] == "fight":
        index_x = random.randint(0, 9)
        index_y = random.randint(0, 9)
        if cells_p1[index_y][index_x] not in ["-", "+", "*"]:
            x = (-N - 1) * SIZE + index_x * SIZE + SIZE / 2
            y = N//2 * SIZE - index_y * SIZE - SIZE / 2
            fight_click(x, y)
            