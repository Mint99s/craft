# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw

TILE_SIZE = 32
ITEM_SIZE = 16
SPRITE_SIZE = 32
UI_SIZE = 64

def create_player():
    img = Image.new('RGBA', (SPRITE_SIZE, SPRITE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([8, 4, 24, 16], fill=(255, 200, 150))
    draw.rectangle([12, 8, 14, 10], fill=(0, 0, 0))
    draw.rectangle([18, 8, 20, 10], fill=(0, 0, 0))
    draw.rectangle([14, 12, 18, 14], fill=(200, 100, 100))
    
    draw.rectangle([10, 16, 22, 24], fill=(50, 100, 200))
    
    draw.rectangle([6, 18, 10, 22], fill=(255, 200, 150))
    draw.rectangle([22, 18, 26, 22], fill=(255, 200, 150))
    
    draw.rectangle([10, 24, 14, 32], fill=(100, 80, 60))
    draw.rectangle([18, 24, 22, 32], fill=(100, 80, 60))
    
    return img

def create_tree():
    img = Image.new('RGBA', (SPRITE_SIZE, SPRITE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([12, 16, 20, 32], fill=(139, 69, 19))
    
    draw.rectangle([8, 8, 24, 16], fill=(34, 139, 34))
    draw.rectangle([4, 4, 28, 8], fill=(34, 139, 34))
    draw.rectangle([10, 0, 22, 4], fill=(34, 139, 34))
    
    return img

def create_rock():
    img = Image.new('RGBA', (SPRITE_SIZE, SPRITE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.polygon([(4, 28), (10, 8), (22, 8), (28, 28)], fill=(128, 128, 128))
    draw.polygon([(8, 16), (12, 8), (18, 10), (16, 16)], fill=(160, 160, 160))
    draw.polygon([(16, 20), (20, 12), (26, 16), (24, 24)], fill=(96, 96, 96))
    
    return img

def create_slime():
    img = Image.new('RGBA', (SPRITE_SIZE, SPRITE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([4, 8, 28, 28], fill=(50, 205, 50))
    draw.ellipse([6, 10, 26, 26], fill=(144, 238, 144))
    
    draw.rectangle([10, 14, 12, 16], fill=(0, 0, 0))
    draw.rectangle([20, 14, 22, 16], fill=(0, 0, 0))
    
    draw.ellipse([14, 18, 18, 20], fill=(255, 0, 0))
    
    return img

def create_zombie():
    img = Image.new('RGBA', (SPRITE_SIZE, SPRITE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([8, 4, 24, 16], fill=(128, 128, 128))
    draw.rectangle([10, 8, 13, 12], fill=(255, 0, 0))
    draw.rectangle([19, 8, 22, 12], fill=(255, 0, 0))
    draw.rectangle([13, 13, 19, 15], fill=(0, 0, 0))
    
    draw.rectangle([10, 16, 22, 24], fill=(100, 100, 100))
    
    draw.rectangle([6, 18, 10, 22], fill=(128, 128, 128))
    draw.rectangle([22, 18, 26, 22], fill=(128, 128, 128))
    
    draw.rectangle([10, 24, 14, 32], fill=(80, 80, 80))
    draw.rectangle([18, 24, 22, 32], fill=(80, 80, 80))
    
    return img

def create_dirt_tile():
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), (139, 90, 43))
    draw = ImageDraw.Draw(img)
    
    for x in range(0, TILE_SIZE, 4):
        for y in range(0, TILE_SIZE, 4):
            if (x + y) % 8 == 0:
                draw.rectangle([x, y, x+2, y+2], fill=(120, 70, 30))
    return img

def create_grass_tile():
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), (34, 139, 34))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 24, TILE_SIZE, TILE_SIZE], fill=(139, 90, 43))
    
    for x in range(0, TILE_SIZE, 4):
        for y in range(0, 24, 4):
            if (x + y) % 8 == 0:
                draw.rectangle([x, y, x+2, y+2], fill=(50, 205, 50))
    return img

def create_stone_tile():
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), (128, 128, 128))
    draw = ImageDraw.Draw(img)
    
    for x in range(0, TILE_SIZE, 4):
        for y in range(0, TILE_SIZE, 4):
            if (x + y) % 12 == 0:
                draw.rectangle([x, y, x+3, y+3], fill=(150, 150, 150))
            elif (x + y) % 8 == 0:
                draw.rectangle([x, y, x+2, y+2], fill=(100, 100, 100))
    return img

def create_wood_tile():
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), (139, 69, 19))
    draw = ImageDraw.Draw(img)
    
    for y in range(0, TILE_SIZE, 8):
        draw.rectangle([0, y, TILE_SIZE, y+1], fill=(100, 50, 10))
    
    for x in range(0, TILE_SIZE, 8):
        for y in range(0, TILE_SIZE, 8):
            if (x + y) % 16 == 0:
                draw.rectangle([x, y, x+1, y+1], fill=(160, 90, 30))
    return img

def create_sand_tile():
    img = Image.new('RGBA', (TILE_SIZE, TILE_SIZE), (238, 214, 175))
    draw = ImageDraw.Draw(img)
    
    for x in range(0, TILE_SIZE, 4):
        for y in range(0, TILE_SIZE, 4):
            if (x * y) % 16 == 0:
                draw.rectangle([x, y, x+1, y+1], fill=(210, 180, 140))
    return img

def create_axe():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([6, 8, 8, 16], fill=(139, 69, 19))
    
    draw.rectangle([8, 4, 14, 10], fill=(192, 192, 192))
    draw.rectangle([10, 4, 12, 8], fill=(255, 255, 255))
    
    return img

def create_pickaxe():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([6, 8, 8, 16], fill=(139, 69, 19))
    
    draw.rectangle([8, 2, 10, 8], fill=(192, 192, 192))
    draw.rectangle([4, 2, 14, 4], fill=(192, 192, 192))
    draw.rectangle([6, 2, 12, 3], fill=(255, 255, 255))
    
    return img

def create_sword():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([6, 12, 10, 16], fill=(139, 69, 19))
    
    draw.rectangle([4, 10, 12, 12], fill=(192, 192, 192))
    
    draw.rectangle([6, 2, 10, 10], fill=(192, 192, 192))
    draw.rectangle([7, 2, 9, 6], fill=(255, 255, 255))
    
    return img

def create_wood_item():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([2, 4, 14, 12], fill=(139, 69, 19))
    draw.rectangle([4, 4, 12, 6], fill=(222, 184, 135))
    draw.rectangle([4, 10, 12, 12], fill=(222, 184, 135))
    
    return img

def create_stone_item():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.polygon([(2, 14), (6, 2), (14, 4), (12, 14)], fill=(128, 128, 128))
    draw.polygon([(6, 8), (8, 4), (12, 6), (10, 10)], fill=(160, 160, 160))
    
    return img

def create_apple():
    img = Image.new('RGBA', (ITEM_SIZE, ITEM_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.ellipse([2, 4, 14, 14], fill=(255, 0, 0))
    draw.ellipse([4, 6, 12, 12], fill=(255, 100, 100))
    
    draw.rectangle([6, 2, 8, 4], fill=(34, 139, 34))
    
    return img

def create_hotbar_slot():
    img = Image.new('RGBA', (UI_SIZE, UI_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, UI_SIZE, UI_SIZE], fill=(80, 80, 80, 200))
    draw.rectangle([2, 2, UI_SIZE-2, UI_SIZE-2], fill=(50, 50, 50, 200))
    
    return img

def create_hotbar_selected():
    img = Image.new('RGBA', (UI_SIZE, UI_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, UI_SIZE, UI_SIZE], fill=(255, 255, 0, 200))
    draw.rectangle([2, 2, UI_SIZE-2, UI_SIZE-2], fill=(50, 50, 50, 200))
    
    return img

def main():
    print("正在生成游戏素材...")
    
    sprites = {
        'player.png': create_player(),
        'tree.png': create_tree(),
        'rock.png': create_rock(),
        'slime.png': create_slime(),
        'zombie.png': create_zombie(),
    }
    
    for name, img in sprites.items():
        img.save(f'f:/craft/assets/sprites/{name}')
        print(f'已生成: assets/sprites/{name}')
    
    tiles = {
        'dirt.png': create_dirt_tile(),
        'grass.png': create_grass_tile(),
        'stone.png': create_stone_tile(),
        'wood.png': create_wood_tile(),
        'sand.png': create_sand_tile(),
    }
    
    for name, img in tiles.items():
        img.save(f'f:/craft/assets/tiles/{name}')
        print(f'已生成: assets/tiles/{name}')
    
    items = {
        'axe.png': create_axe(),
        'pickaxe.png': create_pickaxe(),
        'sword.png': create_sword(),
        'wood.png': create_wood_item(),
        'stone.png': create_stone_item(),
        'apple.png': create_apple(),
    }
    
    for name, img in items.items():
        img.save(f'f:/craft/assets/items/{name}')
        print(f'已生成: assets/items/{name}')
    
    ui = {
        'hotbar_slot.png': create_hotbar_slot(),
        'hotbar_selected.png': create_hotbar_selected(),
    }
    
    for name, img in ui.items():
        img.save(f'f:/craft/assets/ui/{name}')
        print(f'已生成: assets/ui/{name}')
    
    print("\n所有素材生成完成!")

if __name__ == '__main__':
    main()
