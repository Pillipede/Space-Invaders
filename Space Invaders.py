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
        self.lives=2

    def draw(self, screen):
        if self.lives == 0:
            running = False
        #pygame.draw.rect(screen, (0, 255, 0), (self.x, self.y, self.width, self.width))
        screen.blit(self.image, (self.x, self.y))
        #add the enemy collisions here when the enemy bullet hits

class playerbullet():
    def __init__(self, x, y, vel, width, height):
        self.x=x
        self.y=y
        self.vel=vel
        self.width=width
        self.height=height
        self.hitbox=0
        #self.(screen) #this could be used later for sound effects

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 0, 255), (self.x-(self.width/2), self.y, self.width, self.height))
        self.hitbox=pygame.Rect(self.x, self.y, self.width, self.height)
        self.y-=self.vel

class enemy():
    def __init__(self, x, y, xvel, yvel, width):
        self.x=x
        self.y=y
        self.xvel=xvel
        self.yvel=yvel
        self.width=width
        self.colour=0
        

    def draw(self, screen):
        self.hitbox=pygame.Rect(self.x, self.y, self.width, self.width)
        pygame.draw.rect(screen, (255, self.colour, 0), self.hitbox)
        self.x += self.xvel
        if self.x > 1250 or self.x < 30:
            self.xvel*=-1
            self.x += self.xvel
            self.y +=self.yvel

    def collide(self):
        for i in p1_bullets:
            #print(self.hitbox, i.hitbox)
            if pygame.Rect.colliderect(self.hitbox, i.hitbox) == True:
                self.colour=255
                
        
    


p1 = player(1280/2, 660, 40)

dummy = enemy(40, 40, 5, 10, 40)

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

    dummy.draw(screen)
    dummy.collide()
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and p1.x > 30:
            p1.x -= 10
    if keys[pygame.K_d] and p1.x + p1.width < 1250:
            p1.x += 10


    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
