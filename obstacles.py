import pygame


class Obstacle_block(pygame.sprite.Sprite):
    def __init__(self , x , y):
        super().__init__()
        self.image = pygame.Surface((13,13))
        self.rect = self.image.get_rect(topleft = (x,y))
        self.image.fill((255,0,0))
        self.health = 3
        
    def damage(self):
        self.health -= 1
        if self.health == 2:
            self.image.fill((255, 165, 0))  # Change color to orange
        elif self.health == 1:
            self.image.fill((255, 255, 0))  # Change color to yellow
        if self.health <= 0:
            self.kill()

class Obstacles():
    def __init__(self ,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.obstacle_group = pygame.sprite.Group()
        self.create_obstacle()
    
    def create_obstacle(self):
        for row in range(3):
            for column in range(5):
                block_x = self.x + column * 15
                block_y = self.y + row * 15
                block = Obstacle_block(block_x, block_y)
                self.obstacle_group.add(block)
        
                
        
    