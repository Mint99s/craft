# -*- coding: utf-8 -*-
import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import INVENTORY_SIZE, HOTBAR_SIZE
from src.systems.item import Item

class Inventory:
    def __init__(self):
        self.slots = [None] * INVENTORY_SIZE
        self.hotbar_index = 0
    
    def add_item(self, item_type, count=1):
        count = max(1, count)
        
        for i in range(INVENTORY_SIZE):
            slot = self.slots[i]
            if slot and slot.item_type == item_type and slot.is_stackable():
                space = slot.get_max_stack() - slot.count
                if space >= count:
                    slot.count += count
                    return True
                else:
                    slot.count = slot.get_max_stack()
                    count -= space
        
        for i in range(INVENTORY_SIZE):
            if self.slots[i] is None:
                max_stack = Item(item_type).get_max_stack()
                add_count = min(count, max_stack)
                self.slots[i] = Item(item_type, add_count)
                count -= add_count
                if count <= 0:
                    return True
        
        return count <= 0
    
    def remove_item(self, item_type, count=1):
        remaining = count
        
        for i in range(INVENTORY_SIZE):
            if remaining <= 0:
                break
            slot = self.slots[i]
            if slot and slot.item_type == item_type:
                if slot.count > remaining:
                    slot.count -= remaining
                    remaining = 0
                else:
                    remaining -= slot.count
                    self.slots[i] = None
        
        return remaining == 0
    
    def get_item_count(self, item_type):
        count = 0
        for slot in self.slots:
            if slot and slot.item_type == item_type:
                count += slot.count
        return count
    
    def has_item(self, item_type, count=1):
        return self.get_item_count(item_type) >= count
    
    def get_hotbar_item(self):
        if 0 <= self.hotbar_index < HOTBAR_SIZE:
            return self.slots[self.hotbar_index]
        return None
    
    def switch_hotbar(self, index):
        if 0 <= index < HOTBAR_SIZE:
            self.hotbar_index = index
    
    def swap_slots(self, index1, index2):
        if 0 <= index1 < INVENTORY_SIZE and 0 <= index2 < INVENTORY_SIZE:
            self.slots[index1], self.slots[index2] = self.slots[index2], self.slots[index1]
    
    def get_slot(self, index):
        if 0 <= index < INVENTORY_SIZE:
            return self.slots[index]
        return None
    
    def set_slot(self, index, item):
        if 0 <= index < INVENTORY_SIZE:
            self.slots[index] = item
    
    def clear_slot(self, index):
        if 0 <= index < INVENTORY_SIZE:
            item = self.slots[index]
            self.slots[index] = None
            return item
        return None
