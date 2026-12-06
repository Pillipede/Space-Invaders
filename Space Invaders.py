import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

p1_bullets=[]

class player():
    def __init__(self, x, y, width):
        self.x=x
        self.y=y
        self.width=width
        self.image=pygame.image.load("turret.png")

    def draw(self, screen):
        #pygame.draw.rect(screen, (0, 255, 0), (self.x, self.y, self.width, self.width))
        screen.blit(self.image, (self.x, self.y))
class playerbullet():
    def __init__(self, x, y, vel, width, height):
        self.x=x
        self.y=y
        self.vel=vel
        self.width=width
        self.height=height
        #self.(screen) #this could be used later for sound effects

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 0, 255), (self.x-(self.width/2), self.y, self.width, self.height))
        self.y-=self.vel
        
    


p1 = player (1280/2, 660, 40)    

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: #putting the space input as a KEYDOWN event instead of a get_pressed allows it to execute only once per press
            p1_bullets.append(playerbullet((p1.x +(p1.width/2)), p1.y, 10, 5, 15))
            
    screen.fill("black")

        #this for loop makes the bullets move upwards and check for collisions
    for i in p1_bullets:
        i.draw(screen)

        if i.y <=0:
            p1_bullets.remove(i)
    
    p1.draw(screen)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and p1.x > 30:
            p1.x -= 10
    if keys[pygame.K_d] and p1.x + p1.width < 1250:
            p1.x += 10


    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
