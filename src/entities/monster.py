# -*- coding: utf-8 -*-
import pygame
import sys
import os
import random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import (
    TILE_SIZE, GRAVITY, TILE_TYPES, WORLD_WIDTH, WORLD_HEIGHT
)

class Monster:
    def __init__(self, x, y, monster_type='slime'):
        self.x = x
        self.y = y
        self.monster_type = monster_type
        
        if monster_type == 'slime':
            self.width = 28
            self.height = 20
            self.speed = 2
            self.jump_force = -8
            self.health = 20
            self.damage = 5
            self.color = (50, 205, 50)
        else:
            self.width = 28
            self.height = 32
            self.speed = 1.5
            self.jump_force = -10
            self.health = 30
            self.damage = 10
            self.color = (128, 128, 128)
        
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        self.facing = 'right'
        self.attack_cooldown = 0
        self.move_timer = 0
        self.move_direction = random.choice([-1, 1])
        
        self.image = None
        self.load_image()
    
    def load_image(self):
        image_name = 'slime.png' if self.monster_type == 'slime' else 'zombie.png'
        image_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'assets', 'sprites', image_name
        )
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
    
    def update(self, world, player, delta_time):
        self.move_timer += delta_time
        
        if self.move_timer > 2000:
            self.move_timer = 0
            self.move_direction = random.choice([-1, 1])
        
        dx = player.x - self.x
        dy = player.y - self.y
        distance = (dx ** 2 + dy ** 2) ** 0.5
        
        if distance < 200:
            if dx > 10:
                self.velocity_x = self.speed
                self.facing = 'right'
            elif dx < -10:
                self.velocity_x = -self.speed
                self.facing = 'left'
            else:
                self.velocity_x = 0
            
            if self.on_ground and dy < -30:
                self.velocity_y = self.jump_force
                self.on_ground = False
        else:
            self.velocity_x = self.speed * self.move_direction
            if self.move_direction > 0:
                self.facing = 'right'
            else:
                self.facing = 'left'
        
        self.velocity_y += GRAVITY
        
        self.x += self.velocity_x
        self.check_collision_x(world)
        
        self.y += self.velocity_y
        self.check_collision_y(world)
        
        if self.attack_cooldown > 0:
            self.attack_cooldown -= delta_time
    
    def check_collision_x(self, world):
        tile_left = int(self.x / TILE_SIZE)
        tile_right = int((self.x + self.width) / TILE_SIZE)
        tile_top = int(self.y / TILE_SIZE)
        tile_bottom = int((self.y + self.height - 1) / TILE_SIZE)
        
        for y in range(tile_top, tile_bottom + 1):
            for x in range(tile_left, tile_right + 1):
                if 0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                    tile_type = world[y][x]
                    if tile_type in TILE_TYPES and TILE_TYPES[tile_type]['solid']:
                        if self.velocity_x > 0:
                            self.x = x * TILE_SIZE - self.width
                            self.move_direction = -1
                        elif self.velocity_x < 0:
                            self.x = (x + 1) * TILE_SIZE
                            self.move_direction = 1
    
    def check_collision_y(self, world):
        tile_left = int(self.x / TILE_SIZE)
        tile_right = int((self.x + self.width - 1) / TILE_SIZE)
        tile_top = int(self.y / TILE_SIZE)
        tile_bottom = int((self.y + self.height) / TILE_SIZE)
        
        self.on_ground = False
        
        for y in range(tile_top, tile_bottom + 1):
            for x in range(tile_left, tile_right + 1):
                if 0 <= x < WORLD_WIDTH and 0 <= y < WORLD_HEIGHT:
                    tile_type = world[y][x]
                    if tile_type in TILE_TYPES and TILE_TYPES[tile_type]['solid']:
                        if self.velocity_y > 0:
                            self.y = y * TILE_SIZE - self.height
                            self.velocity_y = 0
                            self.on_ground = True
                        elif self.velocity_y < 0:
                            self.y = (y + 1) * TILE_SIZE
                            self.velocity_y = 0
    
    def can_attack(self, player):
        if self.attack_cooldown > 0:
            return False
        
        dx = abs(player.x - self.x)
        dy = abs(player.y - self.y)
        
        return dx < 40 and dy < 40
    
    def attack(self, player):
        if self.can_attack(player):
            player.take_damage(self.damage)
            self.attack_cooldown = 1000
            return True
        return False
    
    def take_damage(self, amount):
        self.health -= amount
        return self.health <= 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen, camera_x, camera_y):
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)
        
        if self.image:
            if self.facing == 'left':
                flipped_image = pygame.transform.flip(self.image, True, False)
                screen.blit(flipped_image, (screen_x, screen_y))
            else:
                screen.blit(self.image, (screen_x, screen_y))
        else:
            pygame.draw.rect(
                screen, self.color,
                (screen_x, screen_y, self.width, self.height)
            )
