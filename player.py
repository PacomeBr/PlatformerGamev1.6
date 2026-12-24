import pygame, time, os, math
from sounds import Sound_sfx
from Tile import *

class Player():
    
    def __init__(self, x, y,image_path,player_size, hitbox_size, speed, jump_power, gravity, screen_size, screen_surface):
        original_image = pygame.image.load(image_path).convert_alpha()
        self.screen_surface = screen_surface
        self.screen_size = screen_size
        self.image = pygame.transform.scale(original_image, player_size)
        self.player_size = self.screen_size[0] / 29, self.screen_size[0] /29
        self.player_x = 0
        self.player_y = 0
        self.image_size = self.player_size
        self.speed = speed
        self.jump_power = jump_power
        self.gravity = gravity
        self.base_gravity = gravity
        self.max_fall_speed = 10
        self.vel_y = 0
        self.previous_vel_y = 0
        self.levels_coordonate = [(115,520), (60,519), (100,200), (115,150), (115,520), (115,520)]
        self.on_ground = False
        self.isJumping = False
        self.isFalling = False
        self.isIdle = True
        self.isWalking = False
        self.facing_right = True
        self.climBingLadder = False
        self.touchingLadder = False
        self.having_key = False
        self.lever_on = False
        self.bounce_jump_power = 18
        self.dx = 0
        self.dy = 0
        self.current_level = 0
        self.hitbox_size = hitbox_size
        self.hitbox = 0
        self.tilemap = self.load_map()
        self.intecract_object_path = os.getcwd() + "/assets/interact_object"
        self.key = None
        self.index = 0
        self.delai_ms = 1000  
        self.dernier_temps = pygame.time.get_ticks()
        self.ladder_speed = gravity / 4
        self.max_ladder_speed = -5
        #sounds
        pygame.mixer.pre_init(44100, -16, 2, 512)
        self.walk_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4, 20, True)
        self.ladder_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4, 20, True)
        self.jump_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.2)
        self.key_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.door_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.lever_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.bouncer_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.die_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.error_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4, 40, True)
        #load map
        
        
    def player_input(self):
        self.key = pygame.key.get_pressed()
        self.dx = 0
        
        
                      
        if self.key[pygame.K_LEFT] or self.key[pygame.K_q]:
            self.dx = -self.speed
            
            
                
        if self.key[pygame.K_RIGHT] or self.key[pygame.K_d]:
            self.dx = self.speed
            
                
        if (self.key[pygame.K_SPACE] or self.key[pygame.K_UP] or self.key[pygame.K_z]) and self.on_ground:
            self.vel_y = -self.jump_power
            self.jump_sfx.Play_sfx("jump")
            
    
    def add_animation(self, animation_list, path):
        list_state = []
        for i in range(len(animation_list)):
            list_state.append(path +'/'+ animation_list[i]+'.bmp')
        return list_state
    
    def animate(self, list_state, delay):
        maintenant = pygame.time.get_ticks()
        if len(list_state) == 1:
            self.index = 0
            current_sprite = pygame.image.load(list_state[self.index])
            current_sprite = pygame.transform.scale(current_sprite.convert_alpha(), self.player_size)
            self.image = current_sprite
        else:
            if maintenant - self.dernier_temps >= delay:
                self.dernier_temps = maintenant
                current_sprite = pygame.image.load(list_state[self.index -1])
                current_sprite = pygame.transform.scale(current_sprite.convert_alpha(), self.player_size)
                self.image = current_sprite  # stocke l'image originale non flipée
                self.index = (self.index + 1 ) % len(list_state)
    def animator_rule(self):
        animation_path = os.getcwd()+'/assets/Animations'
        
        idle_folder = '/idle'
        idle_list = ["idle_0", "idle_1"]
        idle = self.add_animation(idle_list, animation_path + idle_folder)
        
        walk_folder = '/walk'
        walk_list = ["walk_0", "walk_1", "walk_2"]
        walk = self.add_animation(walk_list, animation_path + walk_folder)
        
        jump_folder = '/jump'
        jump_list = ["jump_0"]
        jump = self.add_animation(jump_list, animation_path + jump_folder)
        
        fall_folder = '/fall'
        fall_list = ["fall_0"]
        fall = self.add_animation(fall_list, animation_path + fall_folder)
        
        if self.isWalking:
            self.animate(walk, 50)
        elif self.isJumping:
            self.animate(jump,0)
        elif self.isFalling:
            self.animate(fall,0)
        else:
            self.animate(idle, 800)
            
    def apply_gravity(self):
        if self.touchingLadder and not self.climBingLadder and self.isFalling:
            self.ladder_sfx.Play_sfx("ladder_down")
            self.max_fall_speed  = 2
            self.gravity = self.ladder_speed
        else:
            self.max_fall_speed = 10
            self.gravity = self.base_gravity
        
        self.vel_y += self.gravity
        if self.vel_y > self.max_fall_speed:  # vitesse terminale
            self.vel_y = self.max_fall_speed
            
    def flip_if_needed(self):
        # Si le joueur bouge à gauche et regarde à droite, flip l'image
        if self.dx < 0 and self.facing_right:
            self.facing_right = False
            self.image = pygame.transform.flip(self.image, True, False)
        # Si le joueur bouge à droite et regarde à gauche, flip l'image
        elif self.dx > 0 and not self.facing_right:
            self.facing_right = True
            self.image = pygame.transform.flip(self.image, True, False)
            
    def move(self, dx, dy, solid_tiles):
        self.on_ground = False
        
        # Mouvement horizontal
        self.hitbox.x += dx
        if self.hitbox.left < 0:
            self.hitbox.left = 0
        elif self.hitbox.right > self.screen_size[0]:
            self.hitbox.right = self.screen_size[0]
        
        for tile in solid_tiles:
            if self.hitbox.colliderect(tile.rect):
                if dx > 0:
                    self.hitbox.right = tile.rect.left
                elif dx < 0:
                    self.hitbox.left = tile.rect.right
            
            
        # Mouvement vertical
        self.hitbox.y += dy
        for tile in solid_tiles:
            if self.hitbox.colliderect(tile.rect):
                if dy > 0:
                    self.hitbox.bottom = tile.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif dy < 0:
                    self.hitbox.top = tile.rect.bottom
                    self.vel_y = 0
                        
    def handle_object_tiles(self, object_tiles, solid_tiles):
        self.current_object_id = None
        door_id = 56
        locked_door_id = 57
        key_id = 96
        bouncer_id = 163
        spike_id = 183
        ladder_ids = {80, 120}
        lever_id = 401
        destroyable_wall_id = 10
        self.touchingLadder = False 
    
        for tile in object_tiles:
            
            if self.hitbox.colliderect(tile.rect):
                self.current_object_id = tile.id_t
                
                # Détection de porte
                if self.key[pygame.K_s] and tile.id_t == door_id:
                    self.current_level += 1
                    self.door_sfx.Play_sfx("door")
                    self.tilemap = self.load_map()
                    
                    
                if self.key[pygame.K_s] and tile.id_t == lever_id:
                    if self.lever_on == False:
                        self.lever_sfx.Play_sfx("lever")
                    else:
                        self.error_sfx.Play_sfx("error")
                    tile.image = pygame.transform.scale(pygame.image.load(os.getcwd()+"/tiles/tile_0400.bmp"), tile.size)
                    self.lever_on = True
                    
                if self.key[pygame.K_s] and tile.id_t == locked_door_id and self.having_key:
                    self.current_level += 1
                    self.door_sfx.Play_sfx("door")
                    self.tilemap = self.load_map()
                    self.having_key = False
                    self.lever_on = False
                # Clé 
                if tile.id_t == key_id:
                    tile.kill()
                    self.key_sfx.Play_sfx("key")
                    self.having_key = True
                # Échelle
                if tile.id_t in ladder_ids:
                    self.touchingLadder = True
                # Bouncer
                
                if tile.id_t == bouncer_id:
                    self.bounce_jump()
                    
                if tile.id_t == spike_id:
                    self.player_death()
                    
        if self.lever_on: 
            for tile in solid_tiles:
                if tile.id_t == destroyable_wall_id:
                    tile.kill()
            
        # La variable touchingLadder 
        if self.touchingLadder and self.key[pygame.K_SPACE]:
            self.climBingLadder = True
        else:
            self.climBingLadder = False
                
    def climb_ladder(self):
        if self.climBingLadder:
            self.ladder_sfx.Play_sfx("ladder_up")
            self.vel_y -= self.ladder_speed
            if self.vel_y < self.max_ladder_speed:  # vitesse terminale
                self.vel_y = self.max_ladder_speed
                
    def bounce_jump(self):
        self.vel_y = -self.bounce_jump_power
        self.bouncer_sfx.Play_sfx("bouncer")
    def player_death(self):
        self.hitbox.centerx = self.levels_coordonate[self.current_level][0]
        self.hitbox.centery= self.levels_coordonate[self.current_level][1]
        self.die_sfx.Play_sfx("die")
    def update(self, solid_tiles, object_tiles):
        self.player_input()
        if not self.climBingLadder:
            self.apply_gravity()
        if self.isWalking:
            self.walk_sfx.Play_sfx("walk")
        
        self.climb_ladder()
        self.dy = self.vel_y
        self.move(self.dx, self.dy, solid_tiles)
        self.handle_object_tiles(object_tiles, solid_tiles)
        # Détection simple et efficace
        self.isJumping = self.vel_y < 0
        self.isFalling = self.vel_y > 0 and not self.on_ground
        self.isWalking = self.on_ground and self.dx != 0
        self.isIdle = self.on_ground and self.vel_y == 0
        self.animator_rule()
        self.flip_if_needed()
        if self.player_y > self.screen_size[1]:
            self.player_death()
    def convert_txt_lst(self, path):
        L = []
        char = ''
        with open(path, 'r') as f:
            contenu = f.read()
            contenu = list(contenu)
            for i in range(len(contenu)):
                if contenu[i] == ',':
                    L.append(int(char))
                    char = ''
                else:
                    char += contenu[i]
        return set(L)
    
    def load_map(self):
        solid_txt_path = os.getcwd()+'/assets/solid_list.txt'
        tile_dict = {i: f"tile_{i:04d}.bmp" for i in range(1, 402)} 
        Tile_size = self.screen_size[0] / 29
        Levels = ["Level_1.csv", "Level_2.csv", "Level_3.csv", "Level_4.csv", "Level_5.csv",  "Level_6.csv"]
        map_path = 'Levels/Level_1.csv'
        tileset_path = 'tiles'
        tile_solid_set = self.convert_txt_lst(solid_txt_path)
        tile_object_set = {56,57,80,96,120,163,183,400,401}
        self.hitbox = pygame.Rect(self.levels_coordonate[self.current_level], self.hitbox_size)
        
        tilemap = TileMap(Levels, self.current_level, tileset_path, tile_dict, tile_solid_set,tile_object_set, Tile_size)
        return tilemap

                
    def get_image(self):
        if self.facing_right:
            return self.image
        else:
            return pygame.transform.flip(self.image, True, False)       
    def draw(self, surface):
        # Centrer l’image sur la hitbox
        image_td = self.get_image()
        image_x = self.hitbox.centerx - self.image_size[0] // 2
        image_y = self.hitbox.centery - self.image_size[1] // 2 - 16
        
        key = pygame.image.load(os.getcwd()+"/tiles/tile_0097.bmp")
        key = pygame.transform.scale(key, self.player_size)
        
        self.player_x = image_x
        self.player_y = image_y
        
        surface.blit(image_td, (self.player_x, self.player_y))
        if self.having_key:
            self.screen_surface.blit(key,(self.player_x, self.player_y - 50))