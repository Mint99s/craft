# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import RECIPES

class CraftingSystem:
    def __init__(self, inventory):
        self.inventory = inventory
    
    def can_craft(self, recipe):
        for item_type, count in recipe['ingredients'].items():
            if not self.inventory.has_item(item_type, count):
                return False
        return True
    
    def craft(self, recipe):
        if self.can_craft(recipe):
            for item_type, count in recipe['ingredients'].items():
                self.inventory.remove_item(item_type, count)
            self.inventory.add_item(recipe['result'], recipe['result_count'])
            return True
        return False
    
    def get_available_recipes(self):
        available = []
        for recipe in RECIPES:
            if self.can_craft(recipe):
                available.append(recipe)
        return available
    
    def get_all_recipes(self):
        return RECIPES
