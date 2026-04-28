# -*- coding: utf-8 -*-
import pygame
import sys
import os
import random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import (
    DAY_LENGTH, NIGHT_START, DAY_START, COLORS,
    MONSTER_SPAWN_RATE, MAX_MONSTERS, WORLD_WIDTH, WORLD_HEIGHT, TILE_SIZE
)
from src.entities.monster import Monster

class GameTime:
    def __init__(self):
        self.current_time = 0
        self.day_count = 1
    
    def update(self, delta_time):
        self.current_time += delta_time
        
        if self.current_time >= DAY_LENGTH:
            self.current_time = 0
            self.day_count += 1
    
    def get_time_percent(self):
        return self.current_time / DAY_LENGTH
    
    def is_night(self):
        return self.current_time >= NIGHT_START
    
    def get_day_count(self):
        return self.day_count
    
    def get_time_string(self):
        hours = int((self.current_time / DAY_LENGTH) * 24)
        minutes = int((self.current_time % (DAY_LENGTH / 24)) / (DAY_LENGTH / 24 / 60))
        return f"{hours:02d}:{minutes:02d}"
    
    def get_sky_color(self):
        time_percent = self.get_time_percent()
        
        if time_percent < 0.25:
            t = time_percent / 0.25
            return self.lerp_color(COLORS['night_blue'], COLORS['sky_blue'], t)
        elif time_percent < 0.5:
            return COLORS['sky_blue']
        elif time_percent < 0.75:
            t = (time_percent - 0.5) / 0.25
            return self.lerp_color(COLORS['sky_blue'], (255, 150, 100), t)
        else:
            t = (time_percent - 0.75) / 0.25
            return self.lerp_color((255, 150, 100), COLORS['night_blue'], t)
    
    def lerp_color(self, color1, color2, t):
        t = max(0, min(1, t))
        return (
            int(color1[0] + (color2[0] - color1[0]) * t),
            int(color1[1] + (color2[1] - color1[1]) * t),
            int(color1[2] + (color2[2] - color1[2]) * t)
        )

class MonsterManager:
    def __init__(self):
        self.monsters = []
    
    def update(self, game_time, world, player, delta_time):
        spawn_rate = MONSTER_SPAWN_RATE
        if game_time.is_night():
            spawn_rate *= 3
        
        if len(self.monsters) < MAX_MONSTERS and random.random() < spawn_rate:
            self.spawn_monster(world, player)
        
        for monster in self.monsters[:]:
            monster.update(world, player, delta_time)
            
            if monster.can_attack(player):
                monster.attack(player)
            
            if monster.health <= 0:
                self.monsters.remove(monster)
    
    def spawn_monster(self, world, player):
        import random
        
        spawn_distance = 300 + random.randint(100, 300)
        spawn_x = player.x + random.choice([-1, 1]) * spawn_distance
        
        spawn_y = 0
        for y in range(WORLD_HEIGHT):
            tile_x = int(spawn_x / TILE_SIZE)
            if 0 <= tile_x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                tile_type = world[y][tile_x]
                if tile_type != 0 and y > 0:
                    spawn_y = (y - 1) * TILE_SIZE
                    break
        
        spawn_x = max(0, min(spawn_x, WORLD_WIDTH * TILE_SIZE - 32))
        
        monster_type = random.choice(['slime', 'zombie'])
        self.monsters.append(Monster(spawn_x, spawn_y, monster_type))
    
    def check_monster_damage(self, player, inventory):
        hotbar_item = inventory.get_hotbar_item()
        damage = 5
        if hotbar_item and hotbar_item.is_tool() and hotbar_item.get_tool_type() == 'sword':
            damage = hotbar_item.get_tool_power()
        
        player_rect = player.get_rect()
        for monster in self.monsters[:]:
            monster_rect = monster.get_rect()
            
            if player_rect.colliderect(monster_rect.inflate(20, 20)):
                if monster.take_damage(damage):
                    self.monsters.remove(monster)
                    return True
        return False
    
    def draw(self, screen, camera_x, camera_y):
        for monster in self.monsters:
            monster.draw(screen, camera_x, camera_y)
