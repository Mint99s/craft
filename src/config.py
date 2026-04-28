# -*- coding: utf-8 -*-
import pygame

pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
FPS = 60
TILE_SIZE = 32

WORLD_WIDTH = 200
WORLD_HEIGHT = 100

GRAVITY = 0.5
PLAYER_SPEED = 5
JUMP_FORCE = -12

MAX_HEALTH = 100
MAX_HUNGER = 100

HUNGER_BASE_DECAY = 0.00003
HEALTH_REGEN_THRESHOLD = 50
HEALTH_REGEN_RATE = 0.00005
HUNGER_COST_FOR_REGEN = 1.0
STARVATION_DAMAGE_RATE = 0.0001

DAY_LENGTH = 36000
NIGHT_START = 18000
DAY_START = 0

MONSTER_SPAWN_RATE = 0.002
MAX_MONSTERS = 10

INVENTORY_SIZE = 36
HOTBAR_SIZE = 9

ITEM_SIZE = 16
UI_SIZE = 64

INTERACTION_RANGE = 5.0

ITEM_TYPES = {
    'wood': {'name': 'Wood', 'stackable': True, 'max_stack': 99, 'tool': False},
    'stone': {'name': 'Stone', 'stackable': True, 'max_stack': 99, 'tool': False},
    'axe': {'name': 'Axe', 'stackable': False, 'max_stack': 1, 'tool': True, 'tool_type': 'axe', 'power': 2},
    'pickaxe': {'name': 'Pickaxe', 'stackable': False, 'max_stack': 1, 'tool': True, 'tool_type': 'pickaxe', 'power': 2},
    'sword': {'name': 'Sword', 'stackable': False, 'max_stack': 1, 'tool': True, 'tool_type': 'sword', 'power': 10},
    'apple': {'name': 'Apple', 'stackable': True, 'max_stack': 20, 'tool': False, 'food': True, 'hunger_restore': 20},
}

RECIPES = [
    {'result': 'axe', 'result_count': 1, 'ingredients': {'wood': 3, 'stone': 1}},
    {'result': 'pickaxe', 'result_count': 1, 'ingredients': {'wood': 3, 'stone': 2}},
    {'result': 'sword', 'result_count': 1, 'ingredients': {'wood': 2, 'stone': 2}},
]

TILE_TYPES = {
    0: {'name': 'air', 'solid': False, 'breakable': False},
    1: {'name': 'grass', 'solid': True, 'breakable': True, 'hardness': 1, 'drops': 'dirt'},
    2: {'name': 'dirt', 'solid': True, 'breakable': True, 'hardness': 1, 'drops': 'dirt'},
    3: {'name': 'stone', 'solid': True, 'breakable': True, 'hardness': 2, 'drops': 'stone'},
    4: {'name': 'wood', 'solid': True, 'breakable': True, 'hardness': 1, 'drops': 'wood'},
    5: {'name': 'sand', 'solid': True, 'breakable': True, 'hardness': 1, 'drops': 'sand'},
}

TILE_ID_MAP = {
    'air': 0,
    'grass': 1,
    'dirt': 2,
    'stone': 3,
    'wood': 4,
    'sand': 5,
}

COLORS = {
    'white': (255, 255, 255),
    'black': (0, 0, 0),
    'red': (255, 0, 0),
    'green': (0, 255, 0),
    'blue': (0, 0, 255),
    'yellow': (255, 255, 0),
    'dark_gray': (50, 50, 50),
    'light_gray': (150, 150, 150),
    'brown': (139, 69, 19),
    'sky_blue': (135, 206, 235),
    'night_blue': (10, 10, 40),
}

FONTS = {
    'small': pygame.font.Font(None, 20),
    'medium': pygame.font.Font(None, 32),
    'large': pygame.font.Font(None, 48),
}
