import pygame
from sprites import *
from config import *
import sys

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load("audio/battle.ogg")
        pygame.mixer.music.set_volume(0.6)
        pygame.mixer.music.play(-1)
        self.screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT), pygame.SCALED)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font('font/GeistPixel.ttf', 32) 
        self.running = True
        pygame.display.set_caption('Relia')
        #camera 
        self.camera_x = 0
        self.camera_y = 0

        self.map_width = len(tilemap[0]) * TILESIZE
        self.map_height = len(tilemap) * TILESIZE
        self.state = "OVERWORLD"
        self.current_enemy = None

        self.character_spritesheet = SpriteSheet('img/reliasprite.png')
        self.terrain_spritesheet = SpriteSheet('img/fence.png')
        self.ground_spritesheet = SpriteSheet('img/granite.png')
        self.attack_spritesheet = SpriteSheet('img/attack.png')
        self.enemy_spritesheet = SpriteSheet('img/enemy.png')
        self.intro_background = pygame.image.load('img/bg.png')
        self.go_background = pygame.image.load('img/gameover.png')
        
    def create_tilemap(self):
        for i, row in enumerate(tilemap):
            for j, column in enumerate(row):

                Ground(self, j, i)

                if column == "B":
                    Block(self, j, i)

                if column == "P":
                    self.player = Player(self, j, i)

                if column == "E":
                    Enemy(self, j, i)
        

    def new(self):
        self.create_tilemap
        self.playing = True

        self.all_sprites = pygame.sprite.LayeredUpdates()
        self.blocks = pygame.sprite.LayeredUpdates()
        self.enemies = pygame.sprite.LayeredUpdates()
        self.attacks = pygame.sprite.LayeredUpdates()

        self.create_tilemap()
       

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    direction = self.player.facing

                    x = self.player.rect.x
                    y = self.player.rect.y

                    if direction == 'up':
                            y -= TILESIZE
                    elif direction == 'down':
                            y += TILESIZE
                    elif direction == 'left':
                            x -= TILESIZE
                    elif direction == 'right':
                            x += TILESIZE

                    Attack(self, x, y)
                    

    def update(self):
        #game loop updates
        self.all_sprites.update()

    def draw(self):
        self.screen.fill('black')
        self.all_sprites.draw(self.screen)
        self.clock.tick(FPS)
        pygame.display.update()

    def main(self):
        # event loop
        while self.playing:
            self.events()

            if self.state == "OVERWORLD":
                self.update()
                self.draw()

                if len(self.enemies) == 0:
                    self.win_screen()

            self.clock.tick(FPS)
           


  

    def game_over(self):
        text = self.font.render('Game Over', True, 'white')
        text_rect = text.get_rect(center=(WIN_WIDTH/2, WIN_HEIGHT/2))
        restart_button = Button(10, WIN_HEIGHT - 60, 120, 50, 'white', 'black', 'Restart', 32)

        for sprite in self.all_sprites:
            sprite.kill()

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()
            if restart_button.is_pressed(mouse_pos, mouse_pressed):
                self.new()
                self.main()

            self.screen.blit(self.go_background, (0,0))
            self.screen.blit(text, text_rect)
            self.screen.blit(restart_button.image, restart_button.rect)
            self.clock.tick(FPS)
            pygame.display.update()

#TODO CREATE BATTLE SYSTEM AND LOGIC IN ORDER TO GET GAME OVER SCREEN

    def win_screen(self):
        self.screen.fill('pink')
        text = self.font.render('You did it.', False, 'brown')
        text_rect = text.get_rect(
            center=(WIN_WIDTH/2, WIN_HEIGHT/2)
        )
        self.screen.blit(text, text_rect)
        pygame.display.update()
        pygame.time.delay(3000)
        self.running = False
        self.playing = False

    def intro_screen(self):
        intro = True 
        title = self.font.render('Relia', False, 'blue')
        title_rect = title.get_rect(x=10, y=10)
        play_button = Button(10, 50, 100, 50, 'white', 'black', 'Play', 32)
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    intro = False
                    self.running = False
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if play_button.is_pressed(mouse_pos, mouse_pressed):
                intro = False
            self.screen.blit(self.intro_background,(0,0))
            self.screen.blit(title, title_rect)
            self.screen.blit(play_button.image, play_button.rect)
            pygame.display.update()
            self.clock.tick(FPS)

g = Game()
g.intro_screen()
g.new()
while g.running:
    g.main()
    g.game_over()
pygame.quit()
sys.exit()