import pygame
import csv
import os

class Tile(pygame.sprite.Sprite):
    def __init__(self, image, x, y, size, solid=False, obj=False, id_t = None):
        self.size = (size,size)
        self.pos_x = x
        self.pos_y = y
        super().__init__()
        self.image = pygame.transform.scale(image, self.size)
        self.rect = self.image.get_rect(topleft=(self.pos_x, self.pos_y))
        self.solid = solid
        self.id_t = id_t

class TileMap:
    def __init__(self, level_list ,level_id , tileset_folder, tile_dict, solid_tiles,object_tiles, tile_size):
        self.tiles = pygame.sprite.Group()
        self.solid_tiles = pygame.sprite.Group()
        self.object_tile = pygame.sprite.Group()
        self.tile_size = tile_size
        self.tile_dict = tile_dict
        self.solid_tile_ids = solid_tiles
        self.object_tile_ids = object_tiles
        self.tile_images = self.load_tile_images(tileset_folder)
        self.load_map(level_list, level_id)

    def load_tile_images(self, folder):
        tile_images = {}
        for tile_id, filename in self.tile_dict.items():
            path = os.path.join(folder, filename)
            if os.path.exists(path):
                image = pygame.image.load(path).convert()
                tile_images[int(tile_id)] = image
            else:
                print(f"⚠️ Image non trouvée : {path}")
        return tile_images

    def load_map(self, csv_path, level_id):
        path_map = "Levels/" + csv_path[level_id]
        with open(path_map, newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=',')
            for y, row in enumerate(reader):
                for x, cell in enumerate(row):
                    try:
                        tile_id = int(cell.strip())
                        if tile_id in self.tile_images:
                            image = self.tile_images[tile_id]
                            is_solid = tile_id in self.solid_tile_ids
                            is_object = tile_id in self.object_tile_ids
                            tile = Tile(image, x * self.tile_size, y * self.tile_size, self.tile_size, solid=is_solid, obj=is_object, id_t = tile_id)
                            self.tiles.add(tile)
                            if is_solid:
                                self.solid_tiles.add(tile)
                            elif is_object:
                                self.object_tile.add(tile)
                    except ValueError:
                        continue

    def draw(self, surface):
        self.tiles.draw(surface)
