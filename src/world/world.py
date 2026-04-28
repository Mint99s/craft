# -*- coding: utf-8 -*-
import pygame
import sys
import os
import random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import (
    WORLD_WIDTH, WORLD_HEIGHT, TILE_SIZE,
    TILE_TYPES, TILE_ID_MAP
)

class World:
    def __init__(self):
        self.tiles = [[0 for _ in range(WORLD_WIDTH)] for _ in range(WORLD_HEIGHT)]
        self.tile_images = {}
        self.resources = []
        self.load_tile_images()
        self.generate_world()
    
    def load_tile_images(self):
        tile_names = {
            1: 'grass',
            2: 'dirt',
            3: 'stone',
            4: 'wood',
            5: 'sand',
        }
        
        base_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'assets', 'tiles'
        )
        
        for tile_id, tile_name in tile_names.items():
            image_path = os.path.join(base_path, f'{tile_name}.png')
            if os.path.exists(image_path):
                self.tile_images[tile_id] = pygame.image.load(image_path).convert_alpha()
                self.tile_images[tile_id] = pygame.transform.scale(
                    self.tile_images[tile_id], (TILE_SIZE, TILE_SIZE)
                )
    
    def generate_world(self):
        height_map = []
        base_height = WORLD_HEIGHT - 20
        for x in range(WORLD_WIDTH):
            noise = random.randint(-3, 3)
            height = base_height + noise
            height_map.append(height)
        
        for x in range(WORLD_WIDTH):
            surface_y = height_map[x]
            
            for y in range(surface_y, WORLD_HEIGHT):
                if y == surface_y:
                    self.tiles[y][x] = TILE_ID_MAP['grass']
                elif surface_y < y <= surface_y + 4:
                    self.tiles[y][x] = TILE_ID_MAP['dirt']
                else:
                    self.tiles[y][x] = TILE_ID_MAP['stone']
        
        self.generate_caves()
        self.generate_resources()
    
    def generate_caves(self):
        for _ in range(50):
            cave_x = random.randint(10, WORLD_WIDTH - 10)
            cave_y = random.randint(WORLD_HEIGHT - 40, WORLD_HEIGHT - 10)
            cave_size = random.randint(3, 8)
            
            for dx in range(-cave_size, cave_size + 1):
                for dy in range(-cave_size, cave_size + 1):
                    if dx * dx + dy * dy <= cave_size * cave_size:
                        x = cave_x + dx
                        y = cave_y + dy
                        if 0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                            self.tiles[y][x] = TILE_ID_MAP['air']
    
    def generate_resources(self):
        tree_count = 50
        rock_count = 30
        
        for _ in range(tree_count):
            x = random.randint(5, WORLD_WIDTH - 5)
            for y in range(WORLD_HEIGHT):
                if self.tiles[y][x] != TILE_ID_MAP['air']:
                    ground_y = y - 1
                    if self.tiles[ground_y][x] == TILE_ID_MAP['grass']:
                        tree_pos_y = ground_y - 1
                        if tree_pos_y >= 0 and self.tiles[tree_pos_y][x] == TILE_ID_MAP['air']:
                            self.resources.append({
                                'type': 'tree',
                                'x': x * TILE_SIZE,
                                'y': tree_pos_y * TILE_SIZE,
                                'health': 5
                            })
                    break
        
        for _ in range(rock_count):
            x = random.randint(5, WORLD_WIDTH - 5)
            for y in range(WORLD_HEIGHT):
                if self.tiles[y][x] != TILE_ID_MAP['air']:
                    ground_y = y - 1
                    if self.tiles[ground_y][x] == TILE_ID_MAP['grass']:
                        rock_pos_y = ground_y
                        if rock_pos_y >= 0:
                            self.resources.append({
                                'type': 'rock',
                                'x': x * TILE_SIZE,
                                'y': rock_pos_y * TILE_SIZE,
                                'health': 8
                            })
                    break
    
    def get_tile(self, x, y):
        tile_x = int(x / TILE_SIZE)
        tile_y = int(y / TILE_SIZE)
        
        if 0 <= tile_x < WORLD_WIDTH and 0 <= tile_y < WORLD_HEIGHT:
            return self.tiles[tile_y][tile_x]
        return 0
    
    def set_tile(self, x, y, tile_type):
        tile_x = int(x / TILE_SIZE)
        tile_y = int(y / TILE_SIZE)
        
        if 0 <= tile_x < WORLD_WIDTH and 0 <= tile_y < WORLD_HEIGHT:
            self.tiles[tile_y][tile_x] = tile_type
            return True
        return False
    
    def break_tile(self, x, y, tool_type=None, tool_power=1):
        tile_x = int(x / TILE_SIZE)
        tile_y = int(y / TILE_SIZE)
        
        if 0 <= tile_x < WORLD_WIDTH and 0 <= tile_y < WORLD_HEIGHT:
            tile_id = self.tiles[tile_y][tile_x]
            if tile_id in TILE_TYPES and TILE_TYPES[tile_id]['breakable']:
                tile_data = TILE_TYPES[tile_id]
                hardness = tile_data['hardness']
                
                if tool_type:
                    if tool_type in ['pickaxe', 'axe']:
                        if tool_power >= hardness:
                            self.tiles[tile_y][tile_x] = TILE_ID_MAP['air']
                            return tile_data.get('drops', None)
                else:
                    if hardness <= 1:
                        self.tiles[tile_y][tile_x] = TILE_ID_MAP['air']
                        return tile_data.get('drops', None)
        
        return None
    
    def place_tile(self, x, y, tile_name):
        tile_x = int(x / TILE_SIZE)
        tile_y = int(y / TILE_SIZE)
        
        if 0 <= tile_x < WORLD_WIDTH and 0 <= tile_y < WORLD_HEIGHT:
            if self.tiles[tile_y][tile_x] == TILE_ID_MAP['air']:
                if tile_name in TILE_ID_MAP:
                    self.tiles[tile_y][tile_x] = TILE_ID_MAP[tile_name]
                    return True
        return False
    
    def get_resource_at(self, x, y):
        for resource in self.resources:
            rx, ry = resource['x'], resource['y']
            if rx <= x < rx + TILE_SIZE and ry <= y < ry + TILE_SIZE:
                return resource
        return None
    
    def damage_resource(self, resource, tool_type=None, tool_power=1):
        if tool_type in ['axe', 'pickaxe']:
            resource['health'] -= tool_power
        else:
            resource['health'] -= 0.5
        
        if resource['health'] <= 0:
            self.resources.remove(resource)
            if resource['type'] == 'tree':
                return 'wood'
            elif resource['type'] == 'rock':
                return 'stone'
        return None
    
    def draw(self, screen, camera_x, camera_y):
        start_tile_x = int(camera_x / TILE_SIZE) - 1
        start_tile_y = int(camera_y / TILE_SIZE) - 1
        end_tile_x = start_tile_x + int(screen.get_width() / TILE_SIZE) + 2
        end_tile_y = start_tile_y + int(screen.get_height() / TILE_SIZE) + 2
        
        start_tile_x = max(0, start_tile_x)
        start_tile_y = max(0, start_tile_y)
        end_tile_x = min(WORLD_WIDTH, end_tile_x)
        end_tile_y = min(WORLD_HEIGHT, end_tile_y)
        
        for y in range(start_tile_y, end_tile_y):
            for x in range(start_tile_x, end_tile_x):
                tile_id = self.tiles[y][x]
                if tile_id != TILE_ID_MAP['air']:
                    screen_x = x * TILE_SIZE - camera_x
                    screen_y = y * TILE_SIZE - camera_y
                    
                    if tile_id in self.tile_images:
                        screen.blit(self.tile_images[tile_id], (screen_x, screen_y))
                    else:
                        colors = {
                            TILE_ID_MAP['grass']: (34, 139, 34),
                            TILE_ID_MAP['dirt']: (139, 90, 43),
                            TILE_ID_MAP['stone']: (128, 128, 128),
                            TILE_ID_MAP['wood']: (139, 69, 19),
                            TILE_ID_MAP['sand']: (238, 214, 175),
                        }
                        color = colors.get(tile_id, (255, 255, 255))
                        pygame.draw.rect(screen, color, (screen_x, screen_y, TILE_SIZE, TILE_SIZE))
    
    def draw_resources(self, screen, camera_x, camera_y):
        for resource in self.resources:
            rx = resource['x'] - camera_x
            ry = resource['y'] - camera_y
            
            if -TILE_SIZE <= rx <= screen.get_width() and -TILE_SIZE <= ry <= screen.get_height():
                if resource['type'] == 'tree':
                    color = (34, 139, 34)
                else:
                    color = (128, 128, 128)
                pygame.draw.rect(screen, color, (rx, ry, TILE_SIZE, TILE_SIZE))
