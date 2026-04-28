# -*- coding: utf-8 -*-
import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, HOTBAR_SIZE, INVENTORY_SIZE,
    MAX_HEALTH, MAX_HUNGER, COLORS, FONTS, ITEM_SIZE, UI_SIZE,
    RECIPES, TILE_SIZE
)

class GameUI:
    def __init__(self):
        self.show_inventory = False
        self.show_crafting = False
        self.ui_images = {}
        self.load_ui_images()
    
    def load_ui_images(self):
        ui_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'assets', 'ui'
        )
        
        slot_path = os.path.join(ui_path, 'hotbar_slot.png')
        selected_path = os.path.join(ui_path, 'hotbar_selected.png')
        
        if os.path.exists(slot_path):
            self.ui_images['slot'] = pygame.image.load(slot_path).convert_alpha()
        if os.path.exists(selected_path):
            self.ui_images['selected'] = pygame.image.load(selected_path).convert_alpha()
    
    def draw_hotbar(self, screen, inventory):
        hotbar_width = HOTBAR_SIZE * UI_SIZE
        start_x = (SCREEN_WIDTH - hotbar_width) // 2
        start_y = SCREEN_HEIGHT - UI_SIZE - 10
        
        for i in range(HOTBAR_SIZE):
            x = start_x + i * UI_SIZE
            
            if i == inventory.hotbar_index and 'selected' in self.ui_images:
                screen.blit(self.ui_images['selected'], (x, start_y))
            elif 'slot' in self.ui_images:
                screen.blit(self.ui_images['slot'], (x, start_y))
            else:
                border_color = COLORS['yellow'] if i == inventory.hotbar_index else COLORS['dark_gray']
                pygame.draw.rect(screen, border_color, (x, start_y, UI_SIZE, UI_SIZE))
                inner_color = (60, 60, 60) if i == inventory.hotbar_index else (50, 50, 50)
                pygame.draw.rect(screen, inner_color, (x + 2, start_y + 2, UI_SIZE - 4, UI_SIZE - 4))
            
            item = inventory.get_slot(i)
            if item:
                if item.image:
                    item_surface = pygame.transform.scale(item.image, (ITEM_SIZE * 2, ITEM_SIZE * 2))
                    screen.blit(item_surface, (x + (UI_SIZE - ITEM_SIZE * 2) // 2, start_y + (UI_SIZE - ITEM_SIZE * 2) // 2))
                
                if item.is_stackable() and item.count > 1:
                    count_text = FONTS['small'].render(str(item.count), True, COLORS['white'])
                    screen.blit(count_text, (x + UI_SIZE - count_text.get_width() - 5, start_y + UI_SIZE - count_text.get_height() - 5))
    
    def draw_status_bars(self, screen, player):
        bar_width = 200
        bar_height = 20
        start_x = 10
        start_y = 10
        
        pygame.draw.rect(screen, COLORS['dark_gray'], (start_x, start_y, bar_width, bar_height))
        health_percent = player.health / MAX_HEALTH
        health_color = (
            int(255 * (1 - health_percent)),
            int(255 * health_percent),
            0
        )
        pygame.draw.rect(screen, health_color, (start_x, start_y, int(bar_width * health_percent), bar_height))
        pygame.draw.rect(screen, COLORS['white'], (start_x, start_y, bar_width, bar_height), 2)
        
        health_text = FONTS['small'].render(f"Health: {int(player.health)}/{MAX_HEALTH}", True, COLORS['white'])
        screen.blit(health_text, (start_x + bar_width + 10, start_y + 2))
        
        start_y += 30
        pygame.draw.rect(screen, COLORS['dark_gray'], (start_x, start_y, bar_width, bar_height))
        hunger_percent = player.hunger / MAX_HUNGER
        hunger_color = (255, 200, 0)
        pygame.draw.rect(screen, hunger_color, (start_x, start_y, int(bar_width * hunger_percent), bar_height))
        pygame.draw.rect(screen, COLORS['white'], (start_x, start_y, bar_width, bar_height), 2)
        
        hunger_text = FONTS['small'].render(f"Hunger: {int(player.hunger)}/{MAX_HUNGER}", True, COLORS['white'])
        screen.blit(hunger_text, (start_x + bar_width + 10, start_y + 2))
    
    def draw_time_info(self, screen, game_time):
        time_text = FONTS['small'].render(
            f"Day {game_time.get_day_count()} - {game_time.get_time_string()}",
            True, COLORS['white']
        )
        screen.blit(time_text, (SCREEN_WIDTH - time_text.get_width() - 10, 10))
        
        if game_time.is_night():
            night_text = FONTS['small'].render("Night - Watch out for monsters!", True, (255, 100, 100))
            screen.blit(night_text, (SCREEN_WIDTH - night_text.get_width() - 10, 35))
    
    def draw_inventory_screen(self, screen, inventory, crafting_system):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        inv_width = 9 * UI_SIZE + 40
        inv_height = 6 * UI_SIZE + 100
        inv_start_x = (SCREEN_WIDTH - inv_width) // 2
        inv_start_y = (SCREEN_HEIGHT - inv_height) // 2
        
        pygame.draw.rect(screen, (80, 80, 80), (inv_start_x, inv_start_y, inv_width, inv_height))
        pygame.draw.rect(screen, COLORS['white'], (inv_start_x, inv_start_y, inv_width, inv_height), 2)
        
        title_text = FONTS['medium'].render("Inventory (Press E to close)", True, COLORS['white'])
        screen.blit(title_text, (inv_start_x + 10, inv_start_y + 10))
        
        rows = 4
        cols = 9
        for row in range(rows):
            for col in range(cols):
                slot_idx = row * cols + col
                x = inv_start_x + 20 + col * UI_SIZE
                y = inv_start_y + 50 + row * UI_SIZE
                
                pygame.draw.rect(screen, COLORS['dark_gray'], (x, y, UI_SIZE, UI_SIZE))
                pygame.draw.rect(screen, (100, 100, 100), (x, y, UI_SIZE, UI_SIZE), 1)
                
                item = inventory.get_slot(slot_idx)
                if item:
                    if item.image:
                        item_surface = pygame.transform.scale(item.image, (ITEM_SIZE * 2, ITEM_SIZE * 2))
                        screen.blit(item_surface, (x + (UI_SIZE - ITEM_SIZE * 2) // 2, y + (UI_SIZE - ITEM_SIZE * 2) // 2))
                    
                    if item.is_stackable() and item.count > 1:
                        count_text = FONTS['small'].render(str(item.count), True, COLORS['white'])
                        screen.blit(count_text, (x + UI_SIZE - count_text.get_width() - 5, y + UI_SIZE - count_text.get_height() - 5))
    
    def draw_crafting_screen(self, screen, crafting_system):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        craft_width = 500
        craft_height = 350
        craft_start_x = (SCREEN_WIDTH - craft_width) // 2
        craft_start_y = (SCREEN_HEIGHT - craft_height) // 2
        
        pygame.draw.rect(screen, (80, 80, 80), (craft_start_x, craft_start_y, craft_width, craft_height))
        pygame.draw.rect(screen, COLORS['white'], (craft_start_x, craft_start_y, craft_width, craft_height), 2)
        
        title_text = FONTS['medium'].render("Crafting (Press C to close)", True, COLORS['white'])
        screen.blit(title_text, (craft_start_x + 10, craft_start_y + 10))
        
        recipes = crafting_system.get_all_recipes()
        available = crafting_system.get_available_recipes()
        
        y_offset = 50
        for recipe in recipes:
            is_available = recipe in available
            color = COLORS['green'] if is_available else COLORS['light_gray']
            
            result_name = recipe['result']
            ingredients = ', '.join([f"{k} x{v}" for k, v in recipe['ingredients'].items()])
            
            recipe_text = FONTS['small'].render(
                f"Craft {result_name}: {ingredients}", True, color
            )
            screen.blit(recipe_text, (craft_start_x + 20, craft_start_y + y_offset))
            
            if is_available:
                hint_text = FONTS['small'].render(
                    f"[Available] Press {recipes.index(recipe) + 1} to craft", 
                    True, COLORS['yellow']
                )
                screen.blit(hint_text, (craft_start_x + 280, craft_start_y + y_offset))
            
            y_offset += 40
        
        hint_text = FONTS['small'].render("Press 1-3 to craft available items", True, COLORS['white'])
        screen.blit(hint_text, (craft_start_x + 20, craft_start_y + craft_height - 30))
    
    def draw_crosshair(self, screen, mouse_pos):
        pygame.draw.line(screen, COLORS['white'], (mouse_pos[0] - 10, mouse_pos[1]), (mouse_pos[0] + 10, mouse_pos[1]), 2)
        pygame.draw.line(screen, COLORS['white'], (mouse_pos[0], mouse_pos[1] - 10), (mouse_pos[0], mouse_pos[1] + 10), 2)
