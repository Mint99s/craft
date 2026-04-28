# -*- coding: utf-8 -*-
import pygame
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TILE_SIZE,
    WORLD_WIDTH, WORLD_HEIGHT, HOTBAR_SIZE,
    MAX_HEALTH, MAX_HUNGER, INTERACTION_RANGE
)
from src.entities.player import Player
from src.world.world import World
from src.world.day_night import GameTime, MonsterManager
from src.systems.inventory import Inventory
from src.systems.crafting import CraftingSystem
from src.systems.save_manager import SaveManager
from src.ui.game_ui import GameUI

class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("2D Survival Craft Game")
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.world = World()
        self.player = self.find_spawn_point()
        self.game_time = GameTime()
        self.monster_manager = MonsterManager()
        self.inventory = Inventory()
        self.crafting_system = CraftingSystem(self.inventory)
        self.save_manager = SaveManager()
        self.game_ui = GameUI()
        
        self.give_starting_items()
        
        self.camera_x = 0
        self.camera_y = 0
        self.update_camera()
        
        self.mine_timer = 0
        self.mine_target = None
        self.last_mine_time = 0
    
    def find_spawn_point(self):
        spawn_x = WORLD_WIDTH // 2 * TILE_SIZE
        spawn_y = 0
        
        for y in range(WORLD_HEIGHT):
            if self.world.tiles[y][WORLD_WIDTH // 2] != 0:
                spawn_y = (y - 5) * TILE_SIZE
                break
        
        return Player(spawn_x, max(500, spawn_y))
    
    def give_starting_items(self):
        self.inventory.add_item('wood', 10)
        self.inventory.add_item('stone', 5)
        self.inventory.add_item('apple', 5)
    
    def update_camera(self):
        target_camera_x = self.player.x - SCREEN_WIDTH // 2
        target_camera_y = self.player.y - SCREEN_HEIGHT // 2
        
        target_camera_x = max(0, min(target_camera_x, WORLD_WIDTH * TILE_SIZE - SCREEN_WIDTH))
        target_camera_y = max(0, min(target_camera_y, WORLD_HEIGHT * TILE_SIZE - SCREEN_HEIGHT))
        
        self.camera_x += (target_camera_x - self.camera_x) * 0.1
        self.camera_y += (target_camera_y - self.camera_y) * 0.1
    
    def is_in_interaction_range(self, world_x, world_y):
        player_center_x = self.player.x + self.player.width // 2
        player_center_y = self.player.y + self.player.height // 2
        
        dx = world_x - player_center_x
        dy = world_y - player_center_y
        distance = (dx * dx + dy * dy) ** 0.5
        
        max_distance = INTERACTION_RANGE * TILE_SIZE
        return distance <= max_distance
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                elif event.key == pygame.K_e:
                    self.game_ui.show_inventory = not self.game_ui.show_inventory
                    if self.game_ui.show_inventory:
                        self.game_ui.show_crafting = False
                
                elif event.key == pygame.K_c:
                    self.game_ui.show_crafting = not self.game_ui.show_crafting
                    if self.game_ui.show_crafting:
                        self.game_ui.show_inventory = False
                
                elif event.key == pygame.K_F5:
                    if self.save_manager.save_game('quicksave', self.player, self.world, self.game_time, self.inventory):
                        print("Game quicksaved")
                
                elif event.key == pygame.K_F9:
                    if self.save_manager.load_game('quicksave', self.player, self.world, self.game_time, self.inventory):
                        print("Game quickloaded")
                
                elif pygame.K_1 <= event.key <= pygame.K_9:
                    hotbar_idx = event.key - pygame.K_1
                    if self.game_ui.show_crafting:
                        recipes = self.crafting_system.get_available_recipes()
                        if hotbar_idx < len(recipes):
                            self.crafting_system.craft(recipes[hotbar_idx])
                    else:
                        self.inventory.switch_hotbar(hotbar_idx)
                
                elif event.key == pygame.K_f:
                    hotbar_item = self.inventory.get_hotbar_item()
                    if hotbar_item and hotbar_item.is_food():
                        self.player.eat_food(hotbar_item.get_hunger_restore())
                        if hotbar_item.count <= 1:
                            self.inventory.slots[self.inventory.hotbar_index] = None
                        else:
                            hotbar_item.count -= 1
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not (self.game_ui.show_inventory or self.game_ui.show_crafting):
                    mouse_world_x = event.pos[0] + self.camera_x
                    mouse_world_y = event.pos[1] + self.camera_y
                    
                    if event.button == 1:
                        if self.is_in_interaction_range(mouse_world_x, mouse_world_y):
                            self.try_mine_or_attack(mouse_world_x, mouse_world_y)
                    elif event.button == 3:
                        if self.is_in_interaction_range(mouse_world_x, mouse_world_y):
                            self.try_place_block(mouse_world_x, mouse_world_y)
            
            elif event.type == pygame.MOUSEWHEEL:
                if not (self.game_ui.show_inventory or self.game_ui.show_crafting):
                    delta = -event.y
                    new_idx = (self.inventory.hotbar_index + delta) % HOTBAR_SIZE
                    self.inventory.switch_hotbar(new_idx)
    
    def try_mine_or_attack(self, world_x, world_y):
        hotbar_item = self.inventory.get_hotbar_item()
        
        monster_hit = False
        for monster in self.monster_manager.monsters:
            mx, my = monster.x, monster.y
            if mx <= world_x < mx + monster.width and my <= world_y < my + monster.height:
                damage = 5
                if hotbar_item and hotbar_item.is_tool() and hotbar_item.get_tool_type() == 'sword':
                    damage = hotbar_item.get_tool_power()
                
                if monster.take_damage(damage):
                    self.monster_manager.monsters.remove(monster)
                monster_hit = True
                break
        
        if not monster_hit:
            resource = self.world.get_resource_at(world_x, world_y)
            if resource:
                tool_type = None
                tool_power = 1
                if hotbar_item and hotbar_item.is_tool():
                    tool_type = hotbar_item.get_tool_type()
                    tool_power = hotbar_item.get_tool_power()
                
                dropped = self.world.damage_resource(resource, tool_type, tool_power)
                if dropped:
                    self.inventory.add_item(dropped, 1)
            else:
                tile_type = self.world.get_tile(world_x, world_y)
                if tile_type != 0:
                    tool_type = None
                    tool_power = 1
                    if hotbar_item and hotbar_item.is_tool():
                        tool_type = hotbar_item.get_tool_type()
                        tool_power = hotbar_item.get_tool_power()
                    
                    dropped = self.world.break_tile(world_x, world_y, tool_type, tool_power)
                    if dropped:
                        self.inventory.add_item(dropped, 1)
    
    def try_place_block(self, world_x, world_y):
        hotbar_item = self.inventory.get_hotbar_item()
        
        if hotbar_item and not hotbar_item.is_tool():
            item_type = hotbar_item.item_type
            
            placeable_tiles = {
                'dirt': 'dirt',
                'stone': 'stone',
                'wood': 'wood',
            }
            
            if item_type in placeable_tiles:
                tile_name = placeable_tiles[item_type]
                if self.world.place_tile(world_x, world_y, tile_name):
                    if hotbar_item.count <= 1:
                        self.inventory.slots[self.inventory.hotbar_index] = None
                    else:
                        hotbar_item.count -= 1
    
    def update(self, delta_time):
        delta_time = min(delta_time, 100)
        
        keys = pygame.key.get_pressed()
        
        if not (self.game_ui.show_inventory or self.game_ui.show_crafting):
            self.player.handle_input(keys)
        
        self.player.update(self.world.tiles, delta_time)
        self.game_time.update(delta_time)
        
        import random
        self.monster_manager.update(self.game_time, self.world.tiles, self.player, delta_time)
        
        self.update_camera()
        
        if self.player.health <= 0:
            print("You died! Respawning...")
            self.player = self.find_spawn_point()
            self.player.health = MAX_HEALTH
            self.player.hunger = MAX_HUNGER
    
    def draw(self):
        sky_color = self.game_time.get_sky_color()
        self.screen.fill(sky_color)
        
        self.world.draw(self.screen, int(self.camera_x), int(self.camera_y))
        self.world.draw_resources(self.screen, int(self.camera_x), int(self.camera_y))
        
        self.monster_manager.draw(self.screen, int(self.camera_x), int(self.camera_y))
        
        self.player.draw(self.screen, int(self.camera_x), int(self.camera_y))
        
        self.game_ui.draw_status_bars(self.screen, self.player)
        self.game_ui.draw_time_info(self.screen, self.game_time)
        self.game_ui.draw_hotbar(self.screen, self.inventory)
        
        if self.game_ui.show_inventory:
            self.game_ui.draw_inventory_screen(self.screen, self.inventory, self.crafting_system)
        
        if self.game_ui.show_crafting:
            self.game_ui.draw_crafting_screen(self.screen, self.crafting_system)
        
        mouse_pos = pygame.mouse.get_pos()
        self.game_ui.draw_crosshair(self.screen, mouse_pos)
        
        pygame.display.flip()
    
    def run(self):
        last_time = pygame.time.get_ticks()
        
        while self.running:
            current_time = pygame.time.get_ticks()
            delta_time = current_time - last_time
            last_time = current_time
            
            self.handle_events()
            self.update(delta_time)
            self.draw()
            
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == '__main__':
    game = Game()
    game.run()
