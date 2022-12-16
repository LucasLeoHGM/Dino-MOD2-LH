from dino_runner.utils.constants import SHOES, SHOES_TYPE
from dino_runner.components.powerups.shoes_up import ShoesUp


class Shoes(ShoesUp):
    def __init__(self):
        self.image = SHOES
        self.type = SHOES_TYPE
        super().__init__(self.image, self.type)