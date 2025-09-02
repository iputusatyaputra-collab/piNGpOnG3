import pygame

Lebar = 600
tinggi = 400

scene_judul = "Bola berapi"
gambar_latar = "lapangan.png"
FPS = pygame.time,Clock()
GAME_ON =True
GAME_OVER = False

SCENE = pygame.display.set_mode((Lebar,tinggi))
LATAR = pygame.transform.scale(pygame.image.load(gambar_latar),(Lebar,tinggi))
pygame.display.set_caption(scene_judul)

pygame.mixer.init()
pygame.mixer.music.load(musik_latar)
pygame.mixer.music.play()

class GameSprite(pygame.sprite.sprite):
    def __init__(self,gambar,x,y,Lebar,tinggi,kecepatan):
        super().__init__()
        self.lebar = Lebar
        self.tinggi = tinggi
        self.gambar =
pygame.transform.scale(pygame.image.load(gambar),(self.lebar,self.tinggi))
        self.kecepatan = kecepatan
        self.rect = self.gambar.get.rect()
        self.rect.x = x
        self.rect.y = y
        def tampil(self):
            SCENE.blit(self.gambar,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def gerak_kiri(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.K_q] and self.rect.y > 0:
            self.rect.y -= self.kecepatan
        if TOMBOL[pygame.K_a] and self.rect.y < scene_tinggi-self.tinggi:
            self.rect.y -= self.kecepatan
    def gerak_kanan(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.K_UP] and self.rect.y > 0:
            self.rect.y -= self.kecepatan
        if TOMBOL[pygame.K_DOWN] and self.rect.y < scene_tinggi-self.tinggi:
            self.rect.y -= self.kecepatan

PLAYER_KIRI = Player(gambar_player,10,10,50,150,20)
PLAYER_KANAN = Player(gambar_player,scene_lebar-100,10,80,150,20)


while GAME_ON:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            GAME_ON=False

    if GAME_OVER == False:
        SCENE.blit(LATAR,(0,0))

    FPS.tick(60)
    pygame.display.update()