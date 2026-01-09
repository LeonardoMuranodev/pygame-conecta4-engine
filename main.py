import numpy as np
import pygame
import sys
import math

# --------| Variables del juego |--------

# Dimensiones
FILAS = 6
COLUMNAS = 7
TAMANIOCAJA = 100 
ancho = COLUMNAS * TAMANIOCAJA
alto = (FILAS + 1) * TAMANIOCAJA # 1 fila mas para poder ver la ficha antes de caer
tamanio = (ancho, alto)
RADIO = int(TAMANIOCAJA / 2 - 5)

# Colores
AZUL = (0, 0, 255)
NEGRO = (0,0,0)
ROJO = (255, 0, 0)
AMARILLO = (255, 255, 0)
VERDE = (0, 255, 0)

# Fuente
pygame.font.init()
FUENTE = pygame.font.SysFont("Arial", 75)

# --------| Funciones del juego |--------

def crear_tablero():
    tablero = np.zeros((FILAS, COLUMNAS))
    return tablero

def dibujar_tablero(board):
    for c in range(COLUMNAS):
        for f in range(FILAS):
            # Dibuja el fondo azul
            pygame.draw.rect(pantalla, AZUL, (c*TAMANIOCAJA, f*TAMANIOCAJA+TAMANIOCAJA, TAMANIOCAJA, TAMANIOCAJA))
            # Dibuja los huecos negros
            pygame.draw.circle(pantalla, NEGRO, (int(c*TAMANIOCAJA+TAMANIOCAJA/2), int(f*TAMANIOCAJA+TAMANIOCAJA+TAMANIOCAJA/2)), RADIO)

    # Dibuja las fichas ya colocadas
    for c in range(COLUMNAS):
        for f in range(FILAS):
            if board[f][c] == 1:
                pygame.draw.circle(pantalla, AMARILLO, (int(c*TAMANIOCAJA+TAMANIOCAJA/2), (alto+TAMANIOCAJA)-int(f*TAMANIOCAJA+TAMANIOCAJA+TAMANIOCAJA/2)), RADIO)
            elif board[f][c] == 2:
                pygame.draw.circle(pantalla, ROJO, (int(c*TAMANIOCAJA+TAMANIOCAJA/2), (alto+TAMANIOCAJA)-int(f*TAMANIOCAJA+TAMANIOCAJA+TAMANIOCAJA/2)), RADIO)
    
    pygame.display.update()

def es_ganador(board, piece):
    # Revisando las posiciones horizontales
    for c in range(COLUMNAS-3):
        for r in range(FILAS):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True
  
    # Verificando las posiciones verticales
    for c in range(COLUMNAS):
        for r in range(FILAS-3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True

    # Verificando diagonales positivas
    for c in range(COLUMNAS-3):
        for r in range(FILAS-3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True 

    # Verificando diagonales negativas
    for c in range(COLUMNAS-3):
        for r in range(3, FILAS):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True 

def lugar_valido(board, col):
    # Verifica si la columna no está llena (si la fila superior está vacía)
    return board[FILAS-1][col] == 0

def obtener_siguiente_fila_disponible(board, col):
    for fila in range(FILAS):
        if board[fila][col] == 0:
            return fila

def soltar_pieza(board, fila, col, piece):
    board[fila][col] = piece

def mostrar_tablero(board):
    print(np.flipud(board))

# --------| Ejecucion del juego |--------
if __name__ == "__main__":
    
    tablero = crear_tablero()
    game_over = False
    turno = 0

    pygame.init()

    pantalla = pygame.display.set_mode(tamanio)
    dibujar_tablero(tablero)

    # --- BUCLE PRINCIPAL ---
    while not game_over:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            
            # Movimiento del mouse (Ficha flotante superior)
            if event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(pantalla, NEGRO, (0,0, ancho,TAMANIOCAJA))
                posx = event.pos[0]
                if turno == 0:
                    pygame.draw.circle(pantalla, AMARILLO, (posx, int(TAMANIOCAJA/2)), RADIO)
                else:
                    pygame.draw.circle(pantalla, ROJO, (posx, int(TAMANIOCAJA/2)), RADIO)

            pygame.display.update()

            # Click del usuario (Soltar ficha)
            if event.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(pantalla, NEGRO, (0,0, ancho, TAMANIOCAJA))
                
                # --- Turno Jugador 1 ---
                if turno == 0:
                    posx = event.pos[0]
                    col = int(math.floor(posx/TAMANIOCAJA))
                
                    if lugar_valido(tablero, col):
                        fila = obtener_siguiente_fila_disponible(tablero, col)
                        soltar_pieza(tablero, fila, col, 1)
                    
                        if es_ganador(tablero, 1):
                            label = FUENTE.render("Jugador 1 Gana!!!", 1, VERDE)
                            pantalla.blit(label, (40,10))
                            game_over = True
            
                # --- Turno Jugador 2 ---
                else:
                    posx = event.pos[0]
                    col = int(math.floor(posx/TAMANIOCAJA))

                    if lugar_valido(tablero, col):
                        row = obtener_siguiente_fila_disponible(tablero, col)
                        soltar_pieza(tablero, row, col, 2)

                        if es_ganador(tablero, 2):
                            label = FUENTE.render("Jugador 2 Gana!!!", 1, VERDE)
                            pantalla.blit(label, (40,10))
                            game_over = True

                # Actualizar y mostrar cambios
                dibujar_tablero(tablero)
                mostrar_tablero(tablero)

                # Cambiar turno (0 o 1)
                turno += 1 
                turno = turno % 2

                if game_over:
                    pygame.time.wait(3000)