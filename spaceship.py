import pygame
import random
from pathlib import Path

from pygame import font
from Bullet import Bullet
from alien import Alien, Tracking_alien, TrackingLaser

class Spaceship(pygame.sprite.Sprite):
        def __init__(self ,  screen_width , screen_height):
                super().__init__()
                
                self.image = pygame.image.load(str(Path(__file__).resolve().with_name("spaceship.png")))
                self.image = pygame.transform.scale(self.image , (150,100))
                self.rect = self.image.get_rect(center = (screen_width /2 , screen_height - 50))
                self.speed = 6
                self.health = 10
                self.screen_width = screen_width
                self.screen_height = screen_height
                self.bullet_group = pygame.sprite.Group()
                self.bullet_ready = True
                self.bullet_time = 0
                self.bullet_cooldown = 200
                self.alien_group = pygame.sprite.Group()
                self.alien_direction = 0.5
                self.create_alien()
                self.alien_bullet_group = pygame.sprite.Group()
                self.tracking_alien = Tracking_alien(
                    screen_width / 2,20,screen_width,screen_height,5)
                self.tracking_alien_group = pygame.sprite.GroupSingle(self.tracking_alien)
                self.run = True
                
                
                
                
        def move(self):
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT] and self.rect.left > 0:
                    self.rect.left -= self.speed
                if keys[pygame.K_RIGHT] and self.rect.right < self.screen_width: 
                    self.rect.right += self.speed   
                if keys[pygame.K_UP] and self.rect.top > 0:
                    self.rect.top -= self.speed
                if keys[pygame.K_DOWN] and self.rect.bottom < self.screen_height:
                    self.rect.bottom += self.speed
                if keys[pygame.K_SPACE] and self.bullet_ready:
                    self.bullet_ready = False
                    bullet = Bullet(self.rect.center , 4 ,self.screen_height)
                    self.bullet_group.add(bullet)
                    self.bullet_time = pygame.time.get_ticks()
                
        
        
        
        def update(self):
            self.move()
            self.bullet_group.update()
            self.alien_bullet_group.update()
            self.tracking_alien_group.update(self)
            self.recharge_bullet()
            self.direction() 
            
            
            
        def recharge_bullet(self):
            if not self.bullet_ready:
                current_time = pygame.time.get_ticks()
                if current_time - self.bullet_time >= self.bullet_cooldown:
                    self.bullet_ready = True
        
        
        def create_alien(self):
            for row in range(5):
                for column in range(9):
                    x = 75 + column * 55
                    y = 110 + row * 55
                    
                    
                    alien = Alien( x , y, self.screen_width)
                    self.alien_group.add(alien)
        def direction(self ):
            for alien in self.alien_group:
                if alien.rect.right >= self.screen_width:
                    self.alien_direction = - 0.5
                    break
                if alien.rect.left <= 0:
                    self.alien_direction = 0.5
                    break
            self.alien_group.update(self.alien_direction)
            
        def alien_shoot(self):
            if self.alien_group.sprites():
                random_alien = random.choice(self.alien_group.sprites())
                bullet_sprite = Bullet(random_alien.rect.center , -5 ,self.screen_height)
                self.alien_bullet_group.add(bullet_sprite) 
                
        def damage(self):
            self.health -= 1
            if self.health <= 0:
                self.kill()
                
                
    
        
                    
            