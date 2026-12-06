import pygame
from sprites import *
from config import *
import sys

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT), pygame.SCALED)
        self.clock = pygame.time.Clock()
        # self.font = pygame.font.Font('Arial, 32) 
        self.running = True
        self.character_spritesheet = SpriteSheet('img/reliasprite.png')
        self.terrain_spritesheet = SpriteSheet('img/fence.png')
        self.ground_spritesheet = SpriteSheet('img/granite.png')
        self.enemy_spritesheet = SpriteSheet('img/enemy.png')
        
    def create_tilemap(self):
        for i, row in enumerate(tilemap):
            for j, column in enumerate(row):
                if column == "B":
                   Block(self, j ,i )
                if column == ".":
                    Ground(self, j, i)
                if column == "P":
                    Player(self, j, i)
                if column == "E":
                    Enemy(self,j,i )
        

    def new(self):
        self.create_tilemap
        self.playing = True

        self.all_sprites = pygame.sprite.LayeredUpdates()
        self.blocks = pygame.sprite.LayeredUpdates()
        self.enemies = pygame.sprite.LayeredUpdates()
        self.attacks = pygame.sprite.LayeredUpdates()

        self.create_tilemap()
       

    def events(self):
        # game loop events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False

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
            self.update()
            self.draw()
       

    def game_over(self):
        pass

    def intro_screen(self):
        pass

g = Game()
g.intro_screen()
g.new()
while g.running:
    g.main()
    g.game_over()
pygame.quit()
sys.exit()