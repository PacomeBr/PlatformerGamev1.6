import pygame

class Sound_sfx:
    
    def __init__(self, sounds_path, volume, frequence = None, repeat = False):
        self.sounds_path = sounds_path
        self.sound_timer = 0
        self.frequence = frequence
        self.volume = volume
        self.repeat = repeat
    def Play_sfx(self, sounds_name):
        sounds_name += ".wav"
        sfx = pygame.mixer.Sound(self.sounds_path + "/" + sounds_name)
        sfx.set_volume(self.volume)
        if self.repeat:
            if self.sound_timer > 0:
                self.sound_timer -= 1
            if self.sound_timer == 0:
                sfx.play()
                self.sound_timer = self.frequence
                
        else:
            sfx.play()
class Music:
    def __init__(self, music_path, volume):
        self.music_path = music_path
        self.volume = volume
    def Play_music(self, music_name):
        pygame.mixer.music.load(self.music_path + "/" + music_name + ".mp3")
        pygame.mixer.music.set_volume(self.volume)
        pygame.mixer.music.play(-1)