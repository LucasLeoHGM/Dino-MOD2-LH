import random

from dino_runner.components.powerups.shoes import Shoes

from dino_runner.utils.constants import BOOTSOUND


class ShoesManager:

    def __init__(self):
        self.shoes_ups = []
        self.when_appears = 0

    def generate_shoes_up(self, score):
        if len(self.shoes_ups) == 0 and self.when_appears == score:
            self.when_appears += random.randint(200, 300)
            self.shoes_ups.append(Shoes())

    def update(self, score, game_speed, player):
        self.generate_shoes_up(score)
        for shoes_up in self.shoes_ups:
            shoes_up.update(game_speed, self.shoes_ups)
            if player.dino_rect.colliderect(shoes_up.rect):
                BOOTSOUND.play()
                game_speed == 0
                self.shoes_ups.remove(shoes_up)
                
                
                

    
                              

    def draw(self, screen):
        for shoes_up in self.shoes_ups:
            shoes_up.draw(screen)
            
    def reset_shoes_ups(self):
        self.shoes_ups = []
        self.when_appears = random.randint(200, 300)