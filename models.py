import pyxel
import random

TRANSPARENT_COLOR = 2


class BaseMonster:
    def __init__(
        self,
        u,
        v,
        w,
        h,
        name,
        type,
        hp,
        attack,
        defense,
        speed,
        compatibility,
        moves,
    ):
        self.u, self.v, self.w, self.h = u, v, w, h
        self.name = name
        self.type = type
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.compatibility = compatibility
        self.moves = moves


class Monster:
    def __init__(self, x, y, base_monster_instance, win_count=0):
        self.x, self.y = x, y
        self.base_monster_instance = base_monster_instance
        self.hp_now = base_monster_instance.hp
        self.win_count = win_count

    def draw_monster(self, is_facing_right=False):
        # モンスターを描画
        if is_facing_right:
            pyxel.blt(
                x=self.x,
                y=self.y,
                img=0,
                u=self.base_monster_instance.u,
                v=self.base_monster_instance.v,
                w=self.base_monster_instance.w * (-1),
                h=self.base_monster_instance.h,
                colkey=TRANSPARENT_COLOR,
                scale=4,
            )
        else:
            pyxel.blt(
                x=self.x,
                y=self.y,
                img=0,
                u=self.base_monster_instance.u,
                v=self.base_monster_instance.v,
                w=self.base_monster_instance.w,
                h=self.base_monster_instance.h,
                colkey=TRANSPARENT_COLOR,
                scale=4,
            )

    def get_result_of_move(self, move, target):
        pass


class Move:
    def __init__(self, name, type, power, accuracy):
        self.name = name
        self.type = type
        self.power = power
        self.accuracy = accuracy


class SelectTriangle:
    def __init__(self, base_x, base_y, delta_y, y1_max):
        pass

    def reset(self, y1_max):
        pass

    def draw(self):
        pass

    def select(self, is_up=False):
        pass
