# -*- coding: utf-8 -*-
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.config import WORLD_WIDTH, WORLD_HEIGHT, INVENTORY_SIZE

class SaveManager:
    def __init__(self, save_dir='saves'):
        self.save_dir = save_dir
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
    
    def save_game(self, filename, player, world, game_time, inventory):
        save_data = {
            'player': {
                'x': player.x,
                'y': player.y,
                'health': player.health,
                'hunger': player.hunger,
            },
            'world': {
                'tiles': [[int(tile) for tile in row] for row in world.tiles],
                'resources': [
                    {
                        'type': res['type'],
                        'x': res['x'],
                        'y': res['y'],
                        'health': res['health']
                    }
                    for res in world.resources
                ]
            },
            'game_time': {
                'current_time': game_time.current_time,
                'day_count': game_time.day_count,
            },
            'inventory': {}
        }
        
        for i in range(INVENTORY_SIZE):
            item = inventory.get_slot(i)
            if item:
                save_data['inventory'][str(i)] = {
                    'item_type': item.item_type,
                    'count': item.count,
                }
        
        filepath = os.path.join(self.save_dir, f'{filename}.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(save_data, f, ensure_ascii=False, indent=2)
        
        return True
    
    def load_game(self, filename, player, world, game_time, inventory):
        filepath = os.path.join(self.save_dir, f'{filename}.json')
        
        if not os.path.exists(filepath):
            return False
        
        with open(filepath, 'r', encoding='utf-8') as f:
            save_data = json.load(f)
        
        player_data = save_data.get('player', {})
        player.x = player_data.get('x', player.x)
        player.y = player_data.get('y', player.y)
        player.health = player_data.get('health', player.health)
        player.hunger = player_data.get('hunger', player.hunger)
        
        world_data = save_data.get('world', {})
        tiles = world_data.get('tiles', [])
        if tiles:
            for y in range(min(len(tiles), WORLD_HEIGHT)):
                for x in range(min(len(tiles[y]), WORLD_WIDTH)):
                    world.tiles[y][x] = tiles[y][x]
        
        resources = world_data.get('resources', [])
        world.resources = []
        for res in resources:
            world.resources.append({
                'type': res['type'],
                'x': res['x'],
                'y': res['y'],
                'health': res['health'],
            })
        
        time_data = save_data.get('game_time', {})
        game_time.current_time = time_data.get('current_time', 0)
        game_time.day_count = time_data.get('day_count', 1)
        
        inv_data = save_data.get('inventory', {})
        for i in range(INVENTORY_SIZE):
            inventory.set_slot(i, None)
        
        for slot_idx_str, item_data in inv_data.items():
            slot_idx = int(slot_idx_str)
            if 0 <= slot_idx < INVENTORY_SIZE:
                from src.systems.item import Item
                item = Item(item_data['item_type'], item_data['count'])
                inventory.set_slot(slot_idx, item)
        
        return True
    
    def list_saves(self):
        if not os.path.exists(self.save_dir):
            return []
        
        saves = []
        for filename in os.listdir(self.save_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.save_dir, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        saves.append({
                            'name': filename[:-5],
                            'day': data.get('game_time', {}).get('day_count', 1),
                        })
                except:
                    continue
        
        return saves
    
    def save_exists(self, filename):
        filepath = os.path.join(self.save_dir, f'{filename}.json')
        return os.path.exists(filepath)
