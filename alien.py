import pygame
from pathlib import Path



class Alien(pygame.sprite.Sprite):
    def __init__(self,x,y,screen_width):
        super().__init__()
        self.image = pygame.image.load(str(Path(__file__).resolve().with_name("Alien.png")))
        self.image = pygame.transform.scale(self.image , (50,50))
        self.rect = self.image.get_rect(topleft = (x,y))
        self.screen_width = screen_width
        self.alien_direction = 1 
        
        
    def move(self , direction):
        self.rect.x += 3 * direction
        
    

        
    def update(self , direction):
        self.move(direction)


class Tracking_alien(pygame.sprite.Sprite):
    def __init__(self,x,y,screen_width , screen_height,health=5):
        super().__init__()
        self.image = pygame.image.load(str(Path(__file__).resolve().with_name("Tracking_alien.png")))
        self.image = pygame.transform.scale(self.image , (50,50))
        self.image = pygame.transform.rotate(self.image , 180)
        self.rect = self.image.get_rect(midtop = (x,y))
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.laser_group = pygame.sprite.Group()
        self.health = health
    
    def alien_move(self,spaceship):
        spaceship_x = spaceship.rect.centerx
        alien_x = self.rect.centerx
        
        if spaceship_x > alien_x:
            self.rect.x += 3
        elif spaceship_x < alien_x:
            self.rect.x -= 3
        
        
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > self.screen_width:
            self.rect.right = self.screen_width
    
    def damage(self):
        self.health -= 1
        if self.health <= 0:
            self.laser_group.empty()
            self.kill()

    def T_shooting(self):
        laser = TrackingLaser(self.rect.midbottom,self.screen_height)
        self.laser_group.add(laser)
        
    def update(self,spaceship):
        self.alien_move(spaceship)
        self.laser_group.update()
        
        

class TrackingLaser(pygame.sprite.Sprite):
    def __init__(self,position,screen_height):
        super().__init__()
        self.image = pygame.Surface((30,80), pygame.SRCALPHA)
        pygame.draw.rect(self.image,(255,0,0),(0,0,30,80),border_radius = 5)
        pygame.draw.rect(self.image,(255,255,255),(5,5,20,70),border_radius = 5)
        self.rect = self.image.get_rect(midtop = position)
        self.speed = 2
        self.screen_height = screen_height
        
    
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > self.screen_height:
            self.kill()
        
        