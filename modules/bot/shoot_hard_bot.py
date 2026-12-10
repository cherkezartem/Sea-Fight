import random
from ..settings import *
from ..ships import *
from ..find_index import *
from ..fight import *

# Клетки, по которым уже стреляли.
SHOT = ["-", "+", "*"]

# Выстрел бота по клетке левого поля.
def bot_fire(index_x, index_y):
    x = (-N - 1) * SIZE + index_x * SIZE + SIZE / 2
    y = N//2 * SIZE - index_y * SIZE - SIZE / 2
    fight_click(x, y)

# для поиска раненого
def find_wounded():
    wounded = []
    for y in range(10):
        for x in range(10):
            if cells_p1[y][x] == "+" and check_ship_alive(cells_p1, x, y):
                wounded.append([x, y])
    return wounded

# для добивки
def find_targets(wounded):
    if len(wounded) == 1:
        x, y = wounded[0]
        targets = [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]
    else:
        list_x = [x for x, y in wounded]
        list_y = [y for x, y in wounded]
        if min(list_y) == max(list_y):
            y = list_y[0]
            targets = [[min(list_x) - 1, y], [max(list_x) + 1, y]]
        else:
            x = list_x[0]
            targets = [[x, min(list_y) - 1], [x, max(list_y) + 1]]
    result = []
    for x, y in targets:
        if 0 <= x <= 9 and 0 <= y <= 9 and cells_p1[y][x] not in SHOT:
            result.append([x, y])
    return result

# для поиска клеток
def find_hunt_cells():
    chess = []
    others = []
    for y in range(10):
        for x in range(10):
            if cells_p1[y][x] not in SHOT:
                if (x + y) % 2 == 0:
                    chess.append([x, y])
                else:
                    others.append([x, y])
    if chess:
        return chess
    return others

def shoot_hard_bot():
    while player_turn[0] == 0 and game_phase[0] == "fight":
        wounded = find_wounded()
        targets = []
        if wounded:
            targets = find_targets(wounded)
        if not targets:
            targets = find_hunt_cells()
        index_x, index_y = random.choice(targets)
        bot_fire(index_x, index_y)