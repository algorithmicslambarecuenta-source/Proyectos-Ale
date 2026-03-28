from pygame import *

init()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 500 - 80:
            self.rect.y += self.speed
    
class Enemy(GameSprite):
    direction = 'izquierda'
    def update(self):
        if self.rect.x <= 470:
            self.direction = "derecha"
        if self.rect.x >= 700 - 85:
            self.direction = "izquierda"
        
        if self.direction == "izquierda":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

window = display.set_mode((700, 500))
display.set_caption('Laberinto')
background = transform.scale(image.load("background.jpg"), (700, 500))

game = True
finish = False
clock = time.Clock()

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()

font.init()
fuente1 = font.SysFont('arial', 70)
wintext = fuente1.render('GANASTE', True, (255, 215, 0))
losetext = fuente1.render('PERDISTE', True, (180, 0, 0))

money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

player = Player('hero.png',5, 420, 4)
monster = Enemy('cyborg.png',620, 280, 2)
final = GameSprite('treasure.png',580, 420, 0)

color = (154, 205, 50)

walls = [
w1 := Wall(154, 205, 50, 100, 20,  400, 10),
w2 := Wall(154, 205, 50, 100, 480,  400, 10),
w3 := Wall(154, 205, 50, 100, 20, 10, 380),
w4 := Wall(154, 205, 50, 200, 100, 10, 380),
w5 := Wall(154, 205, 50, 300, 20, 10, 380),
w6 := Wall(154, 205, 50, 400, 100, 10, 380),
w7 := Wall(154, 205, 50, 500, 20, 10, 380),
]

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        
        if finish != True:
            window.blit(background, (0, 0))
            player.update()
            monster.update()

            player.reset()
            monster.reset()
            final.reset()

            for every_wall in walls:
                every_wall.draw_wall()
            for collide in walls:
                if sprite.collide_rect(player, collide):
                    finish = True
                    window.blit(losetext, (200, 200))
                    kick.play()
            if sprite.collide_rect(player, monster):
                finish = True
                window.blit(losetext, (200, 200))
                kick.play()
            if sprite.collide_rect(player, final):
                finish = True
                window.blit(wintext, (200, 200))
                money.play()

    display.update()
    clock.tick(60)