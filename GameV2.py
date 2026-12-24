import pygame,sys,os
from Tile import TileMap
from player import Player
from menu import Menu
from sounds import Music
pygame.init()
SCREEN = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("ALIEN BIT")
CLOCK = pygame.time.Clock()

# Couleurs
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 200, 0)

screen_size = pygame.display.get_window_size()

player_img_path = os.getcwd()+"/tiles/tile_0240.bmp"
player_size = (64,64)
player_speed = 5
gravity = 0.5
jump_strength = 14
player_hitbsize = (48, 32)
player = Player(200, 500, player_img_path, player_size, player_hitbsize, player_speed, jump_strength, gravity, screen_size, SCREEN)



menu_path = os.getcwd()+"/assets/Menu"
menu = Menu(menu_path, screen_size, SCREEN)
#animations
menu_music = Music(os.getcwd()+"/assets/music", 0.1)
menu_music.Play_music("menu_theme")
# Boucle principale
running = True
while running:
    CLOCK.tick(60)
    SCREEN.fill(BLACK)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    if not menu.game_started:
        menu.menu_handler() 
        
    else:
        player.update(player.tilemap.solid_tiles, player.tilemap.object_tile)
        player.tilemap.draw(SCREEN)
        player.draw(SCREEN)
        pygame.display.flip()

pygame.quit()
sys.exit()
