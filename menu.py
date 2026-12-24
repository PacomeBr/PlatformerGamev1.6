import pygame, os
from sounds import Sound_sfx
class Menu():
    
    def __init__(self, menu_path, screen_size, surface):
        self.surface = surface
        self.menu_path = menu_path
        self.screen_size = screen_size
        self.game_started = False
        self.background = pygame.image.load(menu_path + "/background.bmp")
        self.background = pygame.transform.scale(self.background, self.screen_size)
        self.default_draw_list = ["start_sel","option", "quit"]
        self.draw_menu(self.default_draw_list)
        self.current_index = 0
        self.move_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
        self.select_sfx = Sound_sfx(os.getcwd()+"/assets/sounds_effect", 0.4)
    def menu_handler(self):   
        key = pygame.key.get_pressed()
        
        list_button = ["start", "option", "quit"]
        list_button_sel = ["start_sel", "option_sel", "quit_sel"]

        
        if key[pygame.K_DOWN]:
            self.current_index = (self.current_index + 1) % 3
            list_button[self.current_index] = list_button_sel[self.current_index]
            self.draw_menu(list_button)
            pygame.time.wait(200)
            self.move_sfx.Play_sfx("menu_move")
            
        if key[pygame.K_UP]:
            self.current_index = (self.current_index - 1) % 3
            list_button[self.current_index] = list_button_sel[self.current_index]
            self.draw_menu(list_button)
            pygame.time.wait(200)
            self.move_sfx.Play_sfx("menu_move")
            
        if key[pygame.K_RETURN]:
            self.select_sfx.Play_sfx("menu_select")
            if self.current_index == 0:
                self.game_started = True
            elif self.current_index == 2:
                pygame.quit()

            
    def draw_menu(self, draw_list):
        
        button_size = (496, 336)
        button = None
        self.surface.blit(self.background, (0,0))
        for i in range(len(draw_list)):
            button = pygame.image.load(self.menu_path + "/" + draw_list[i] + ".bmp")
            button = pygame.transform.scale(button, button_size)
            self.surface.blit(button, (0,self.screen_size[1]/2))
            
        
        
        pygame.display.flip()
        