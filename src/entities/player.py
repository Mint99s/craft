# -*- coding: utf-8 -*-
import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import (
    TILE_SIZE, GRAVITY, PLAYER_SPEED, JUMP_FORCE,
    MAX_HEALTH, MAX_HUNGER,
    HUNGER_BASE_DECAY, HEALTH_REGEN_THRESHOLD,
    HEALTH_REGEN_RATE, HUNGER_COST_FOR_REGEN,
    STARVATION_DAMAGE_RATE,
    TILE_TYPES
)

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 28
        self.height = 32
        
        self.velocity_x = 0
        self.velocity_y = 0
        
        self.on_ground = False
        self.facing = 'right'
        
        self.health = MAX_HEALTH
        self.hunger = MAX_HUNGER
        
        self.image = None
        self.load_image()
    
    def load_image(self):
        image_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            'assets', 'sprites', 'player.png'
        )
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        else:
            self.image = pygame.Surface((self.width, self.height))
            self.image.fill((0, 100, 255))
    
    def handle_input(self, keys):
        self.velocity_x = 0
        
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.velocity_x = -PLAYER_SPEED
            self.facing = 'left'
        
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.velocity_x = PLAYER_SPEED
            self.facing = 'right'
        
        if (keys[pygame.K_w] or keys[pygame.K_SPACE] or keys[pygame.K_UP]) and self.on_ground:
            self.velocity_y = JUMP_FORCE
            self.on_ground = False
    
    def update(self, world, delta_time):
        self.hunger -= HUNGER_BASE_DECAY * delta_time
        self.hunger = max(0.0, self.hunger)
        
        if self.hunger > 0:
            if self.hunger > HEALTH_REGEN_THRESHOLD and self.health < MAX_HEALTH:
                health_regen_amount = HEALTH_REGEN_RATE * delta_time
                hunger_cost_amount = health_regen_amount * HUNGER_COST_FOR_REGEN
                
                if self.hunger >= hunger_cost_amount:
                    actual_health_regen = health_regen_amount
                    actual_hunger_cost = hunger_cost_amount
                else:
                    actual_health_regen = self.hunger / HUNGER_COST_FOR_REGEN
                    actual_hunger_cost = self.hunger
                
                self.health += actual_health_regen
                self.hunger -= actual_hunger_cost
                
                self.health = min(self.health, MAX_HEALTH)
                self.hunger = max(0.0, self.hunger)
        else:
            self.health -= STARVATION_DAMAGE_RATE * delta_time
            self.health = max(0.0, self.health)
        
        self.velocity_y += GRAVITY
        
        self.x += self.velocity_x
        self.check_collision_x(world)
        
        self.y += self.velocity_y
        self.check_collision_y(world)
    
    def check_collision_x(self, world):
        tile_left = int(self.x / TILE_SIZE)
        tile_right = int((self.x + self.width) / TILE_SIZE)
        tile_top = int(self.y / TILE_SIZE)
        tile_bottom = int((self.y + self.height - 1) / TILE_SIZE)
        
        for y in range(tile_top, tile_bottom + 1):
            for x in range(tile_left, tile_right + 1):
                if 0 <= x < len(world[0]) and 0 <= y < len(world):
                    tile_type = world[y][x]
                    if tile_type in TILE_TYPES and TILE_TYPES[tile_type]['solid']:
                        if self.velocity_x > 0:
                            self.x = x * TILE_SIZE - self.width
                        elif self.velocity_x < 0:
                            self.x = (x + 1) * TILE_SIZE
    
    def check_collision_y(self, world):
        tile_left = int(self.x / TILE_SIZE)
        tile_right = int((self.x + self.width - 1) / TILE_SIZE)
        tile_top = int(self.y / TILE_SIZE)
        tile_bottom = int((self.y + self.height) / TILE_SIZE)
        
        self.on_ground = False
        
        for y in range(tile_top, tile_bottom + 1):
            for x in range(tile_left, tile_right + 1):
                if 0 <= x < len(world[0]) and 0 <= y < len(world):
                    tile_type = world[y][x]
                    if tile_type in TILE_TYPES and TILE_TYPES[tile_type]['solid']:
                        if self.velocity_y > 0:
                            self.y = y * TILE_SIZE - self.height
                            self.velocity_y = 0
                            self.on_ground = True
                        elif self.velocity_y < 0:
                            self.y = (y + 1) * TILE_SIZE
                            self.velocity_y = 0
    
    def take_damage(self, amount):
        self.health -= amount
        self.health = max(0, self.health)
    
    def eat_food(self, hunger_restore):
        self.hunger += hunger_restore
        self.hunger = min(self.hunger, MAX_HUNGER)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen, camera_x, camera_y):
        if self.image:
            if self.facing == 'left':
                flipped_image = pygame.transform.flip(self.image, True, False)
                screen.blit(flipped_image, (int(self.x - camera_x), int(self.y - camera_y)))
            else:
                screen.blit(self.image, (int(self.x - camera_x), int(self.y - camera_y)))
        else:
            pygame.draw.rect(
                screen, (0, 100, 255),
                (int(self.x - camera_x), int(self.y - camera_y), self.width, self.height)
            )
