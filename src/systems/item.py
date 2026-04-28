# -*- coding: utf-8 -*-
import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import ITEM_TYPES

class Item:
    def __init__(self, item_type, count=1):
        self.item_type = item_type
        self.count = count
        self.image = None
        self.load_image()
    
    def load_image(self):
        image_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'assets', 'items', f'{self.item_type}.png'
        )
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path).convert_alpha()
    
    def get_name(self):
        return ITEM_TYPES.get(self.item_type, {}).get('name', self.item_type)
    
    def is_stackable(self):
        return ITEM_TYPES.get(self.item_type, {}).get('stackable', False)
    
    def get_max_stack(self):
        return ITEM_TYPES.get(self.item_type, {}).get('max_stack', 99)
    
    def is_tool(self):
        return ITEM_TYPES.get(self.item_type, {}).get('tool', False)
    
    def get_tool_type(self):
        return ITEM_TYPES.get(self.item_type, {}).get('tool_type', None)
    
    def get_tool_power(self):
        return ITEM_TYPES.get(self.item_type, {}).get('power', 1)
    
    def is_food(self):
        return ITEM_TYPES.get(self.item_type, {}).get('food', False)
    
    def get_hunger_restore(self):
        return ITEM_TYPES.get(self.item_type, {}).get('hunger_restore', 0)
