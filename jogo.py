
# Jogo de corrida de cavalos desenvolvido pelo PyGame
# Desenvolvido em 04/12/26 - Prof Luiz Gustavo - Senac

# Importando Bibliotecas
import pygame
import random

# Inicializar PyGame
pygame.init()

# Definindo tamanho da tela
tela = pygame.display.set_mode((900,500))

# Definindo titulo da janela
pygame.display.set_caption("Corrida de Pocotos")

# Configurando Cores
VERDE = (40, 120, 60)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
MARROM = (180, 130, 80)

# Configurando Fonte
fonte = pygame.font.SysFont("Arial", 25)
fonte_nome = pygame.font.SysFont("Arial", 16)
fonte_emoji = pygame.font.SysFont("Segoe UI Emoji", 45)

# Posição inicial dos cavalos
posicao = [30,30,30,30,30]

# Nomes para cada cavalo
nomes = [
    "Cavalo 1 - Potro Pocoto",
    "Cavalo 2 - Pé de Pano",
    "Cavalo 3 - Spirit",
    "Cavalo 4 - Pegasos",
    "Cavalo 5 - Eguinha Pocoto"
]

# Posição da linha de chegada
chegada = 820
vencedor = None

# Controla a velocidade do jogo
relogio = pygame.time.Clock()
executando = True
correndo = False

# Loop de execução do jogo
while executando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                posicao = [30,30,30,30,30]
                vencedor = None
                correndo = True

    # Movimentação dos cavalos
    if correndo and vencedor is None:
        for i in range(5):
            posicao[i] += random.randint(1, 8)

            if posicao[i] >= chegada:
                vencedor = nomes[i]
                correndo = False
                break

    # Pintar tela de verde
    tela.fill(VERDE)

    # Mostrar título
    titulo = fonte.render("Corrida de Pocoto", True, BRANCO)
    tela.blit(titulo, (350, 15))

    # Cria 5 pistas
    for pista in range(5):
        y = 60 + pista * 75
        pygame.draw.rect(tela, MARROM, (10, y, 880, 70))

        # Movimento cavalo
        cavalo = fonte_emoji.render("🐎", True, PRETO)
        cavalo = pygame.transform.flip(cavalo, True, False)
        tela.blit(cavalo, (posicao[pista], y))

    # Mostrar vencedor
    if vencedor is not None:
        texto_vencedor = fonte.render("Vencedor: " + vencedor, True, BRANCO)
        tela.blit(texto_vencedor, (250, 450))

    # Atualizar tela
    pygame.display.flip()

    # Controlar FPS
    relogio.tick(30)

pygame.quit()
