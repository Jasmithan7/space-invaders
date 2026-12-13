import pygame
import sys
import random
from pathlib import Path

from spaceship  import Spaceship
from obstacles import Obstacles


screen_width = 800
screen_height = 600



pygame.init()
screen = pygame.display.set_mode((screen_width , screen_height ))
pygame.display.set_caption("My Game")
background = pygame.image.load(
    str(Path(__file__).resolve().with_name("Background.jpg"))
).convert()
background = pygame.transform.scale(background, (screen_width, screen_height))

screen.blit(background, (0, 0))

Clock = pygame.time.Clock()  
font = pygame.font.SysFont("Arial" , 40)


spaceship = Spaceship( screen_width, screen_height)
spaceship_group = pygame.sprite.GroupSingle()
spaceship_group.add(spaceship)




Shoot_bullet = pygame.USEREVENT
Shoot_tracking_laser = pygame.USEREVENT + 1
pygame.time.set_timer(Shoot_bullet , 500)
pygame.time.set_timer(Shoot_tracking_laser, 1500)


def check_collision():
    global score

    for bullet in spaceship.bullet_group:
        tracking_alien_hit = pygame.sprite.spritecollide(
            bullet, spaceship.tracking_alien_group, False
        )
        if tracking_alien_hit:
            bullet.kill()
            score += len(tracking_alien_hit) * 10
            for tracking_alien in tracking_alien_hit:
                tracking_alien.damage()
            continue

        alien_hit =  pygame.sprite.spritecollide(bullet,spaceship.alien_group,True)
        if alien_hit:
            bullet.kill()
            score += len(alien_hit) * 10
            continue
        for obs in obstacles:
                obstacle_hit = pygame.sprite.spritecollide(bullet,obs.obstacle_group,False)
                if obstacle_hit:
                    bullet.kill()
                    for block in obstacle_hit:
                        block.damage()
                    break
    for alien_bullet in spaceship.alien_bullet_group:
        for obs in obstacles:
            obstacle_hit = pygame.sprite.spritecollide(alien_bullet,obs.obstacle_group,False)
        
            if obstacle_hit:
                alien_bullet.kill()
                for block in obstacle_hit:
                    block.damage()
                break
    
        if alien_bullet.alive()and pygame.sprite.collide_rect(alien_bullet,spaceship):
            alien_bullet.kill()
            spaceship.damage()
    for laser in spaceship.tracking_alien.laser_group:
        for obs in obstacles:
            obstacle_hit = pygame.sprite.spritecollide(laser, obs.obstacle_group, False)
            if obstacle_hit:
                laser.kill()
                for block in obstacle_hit:
                    block.damage()
                break

        if laser.alive() and pygame.sprite.collide_rect(laser, spaceship):
            laser.kill()
            spaceship.damage()


def game_menu( screen):
            screen.blit(background, (0, 0))

            game_font = pygame.font.Font(None, 36)
            title = game_font.render("space_invaders", True, (255, 255, 255))
            restart_text = game_font.render("Press R to Restart", True, (255, 255, 255))
            start_text = game_font.render("Press S to start", True, (255, 255, 255))
            quit_text = game_font.render("Press Q to Quit", True, (255, 255, 255))

            screen.blit(title, (230, 150))
            screen.blit(restart_text, (230, 200))
            screen.blit(start_text, (230, 250))
            screen.blit(quit_text, (230, 300))
            
            if spaceship.health <= 0 or (not spaceship.alien_group and not spaceship.tracking_alien_group):
                screen.blit(score_text, (230, 350))
            pygame.display.update()

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_s:
                            return True
                        if event.key == pygame.K_q:
                            return False
                        if event.key == pygame.K_r:
                            return True
            

running = True
while running:
    if not game_menu(screen):
        break
    score = 0
    spaceship = Spaceship(screen_width , screen_height)
    spaceship_group = pygame.sprite.GroupSingle(spaceship)
    
    obstacle = Obstacles(50, 380)
    obstacle1 = Obstacles(150, 380)
    obstacle2 = Obstacles(300, 380)
    obstacle3 = Obstacles(450, 380)
    obstacle4 = Obstacles(600, 380)

    obstacles = [obstacle ,obstacle1 ,obstacle2 ,obstacle3 ,obstacle4 ]

    


    
    game_over = False
    while not game_over:
        
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                game_over = True
                
            
            
            if event.type == Shoot_bullet:
                spaceship.alien_shoot()
            if event.type == Shoot_tracking_laser:
                tracking_alien = spaceship.tracking_alien_group.sprite
                if tracking_alien is not None:
                    tracking_alien.T_shooting()
        if not running:
            break
        
        # Update
        spaceship.update()
        
                
                
        check_collision()
        
        if spaceship.health <= 0 or (not spaceship.alien_group and not spaceship.tracking_alien_group):
            game_over = True
            
        
        # Draw
        screen.blit(background, (0, 0))
        score_text = font.render(f"score:{score}",True,(255,255,255))
        screen.blit(score_text,(20,20))
        lives_text = font.render(f"lives:{spaceship.health}",True,(255,255,255))
        screen.blit(lives_text,(20,60))
        spaceship_group.draw(screen)
        spaceship.bullet_group.draw(screen)
        spaceship.alien_group.draw(screen)
        spaceship.tracking_alien_group.draw(screen)
        
            
        for obs in obstacles:
            obs.obstacle_group.draw(screen)
        spaceship.alien_bullet_group.draw(screen)
        spaceship.tracking_alien.laser_group.draw(screen)
        
        pygame.display.update()
        Clock.tick(60)
    if running:
        running = game_menu(screen)
pygame.quit()
sys.exit()
    

