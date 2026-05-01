import pygame 
import random 


screenW,screenH = 640,480
MOVEspeed = 5 
FontSize = 25

pygame.init()

backgroundIMG = pygame.transform.scale(pygame.image.load("pokemoneredgreen.jpeg"),(screenW,screenH))
font = pygame.font.SysFont("Audiowide",FontSize)

class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
         super().__init__()
         self.image = pygame.Surface([width,height])
         self.image.fill(pygame.Color("lightskyblue"))
         pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
         self.rect = self.image.get_rect()
        
    def move(self,xchange,ychange):
        self.rect.x = max(min(self.rect.x + xchange,screenW - self.rect.width),0)
        self.rect.y = max(min(self.rect.y + ychange,screenH - self.rect.height),0)
screen = pygame.display.set_mode((screenW,screenH))
pygame.display.set_caption("Collision Detection")
all_sprites = pygame.sprite.Group()
sprite1 = Sprite(pygame.Color("Red"),20,30)
sprite1.rect.x,sprite1.rect.y = random.randint(0,screenW - sprite1.rect.width),random.randint(0,screenH - sprite1.rect.height)
sprite2 = Sprite(pygame.Color("Blue"),20,30)
sprite2.rect.x,sprite2.rect.y = random.randint(0,screenW - sprite2.rect.width),random.randint(0,screenH - sprite2.rect.height)

running,won = True,False
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            runnning = False
        if not won:
            keys = pygame.key.get_pressed()
            xchange = (keys[pygame.K_a] - keys[pygame.K_d]) * MOVEspeed
            ychange = (keys[pygame.K_s] - keys[pygame.K_w]) * MOVEspeed
            sprite1.move(xchange,ychange)
            if sprite1.rect.colliderect(sprite2.rect):
                won = True
        screen.blit(backgroundIMG,(0,0))
        all_sprites.draw(screen)
        if won:
            text = font.render("You Win!",True,pygame.Color("white"))
            screen.blit(text,(screenW//2 - text.get_width()//2,screenH//2 - text.get_height()//2))
        pygame.display.flip()
        clock.tick(90)
pygame.quit()              