import pygame,os
from Tile import TileMap

tile_dict = {
    108: "tile_0108.bmp", 107: "tile_0107.bmp", 109: "tile_0109.bmp",
    87: "tile_0087.bmp", 88: "tile_0088.bmp", 89: "tile_0089.bmp",
    64: "tile_0064.bmp", 65: "tile_0065.bmp", 66: "tile_0066.bmp",
    9: "tile_0009.bmp"
}


solid_txt_path = os.getcwd()+'/assets/solid_list.txt'
def convert_txt_lst(path):
    L = []
    char = ''
    with open(path, 'r') as f:
        contenu = f.read()
        list[contenu]
        for i in range(len(contenu)):
            if contenu[i] == ',':
                L.append(int(char))
                char = ''
            else:
                char += contenu[i]
    return set(L)
print(convert_txt_lst(solid_txt_path))







"""
pygame.init()
Tile_size = 64
SCREEN = pygame.display.set_mode((1920, 1080))
CLOCK = pygame.time.Clock()

map_path = 'Levels\Level_test.csv'
tileset_path = 'tiles'
tilemap = TileMap(map_path, tileset_path, tile_dict, Tile_size)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    SCREEN.fill((0, 0, 0))
    tilemap.draw(SCREEN)
    pygame.display.flip()
    CLOCK.tick(60)

pygame.quit()
"""