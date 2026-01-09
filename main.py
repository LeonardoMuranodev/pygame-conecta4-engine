import numpy as np
import pygame
import sys
import math

# --------| Variables del juego |--------
class Conecta4:
    def __init__(self):
        # --- Atributos de Clase (Constantes) ---
        
        # Colores
        self.AMARILLO = (255, 255, 0)
        self.AZUL = (0, 0, 255)
        self.NEGRO = (0, 0, 0)
        self.ROJO = (255, 0, 0)
        self.VERDE = (0, 255, 0)

        # Dimensiones
        self.FILAS = 6
        self.COLUMNAS = 7
        self.TAMANIOCAJA = 100
        
        # Cálculos de tamaño (se hacen una sola vez al iniciar)
        self.ANCHO = self.COLUMNAS * self.TAMANIOCAJA
        # 1 fila mas para poder ver la ficha antes de caer
        self.ALTO = (self.FILAS + 1) * self.TAMANIOCAJA
        self.TAMANIO = (self.ANCHO, self.ALTO)
        self.RADIO = int(self.TAMANIOCAJA / 2 - 5)

        self.tablero = None
        self._configurar_juego()
    
    # Configuraciones 
    def _configurar_juego(self):
        self._tablero = self._crear_tablero()
        self._iniciar_juego()
        self._configurar_pantalla()
        self.dibujar_tablero() 
    
    def _iniciar_juego(self):
        pygame.init()
        pygame.font.init()
    
    def _configurar_pantalla(self):
        self._pantalla = pygame.display.set_mode(self.TAMANIO)

    # Dibujos

    def dibujar_tablero(self):
        for c in range(self.COLUMNAS):
            for f in range(self.FILAS):
                self._dibujar_fondo_azul(c, f)
                self._dibujar_huecos_negros(c, f)
                
                # Calculamos coordenadas
                x_pixel = c * self.TAMANIOCAJA + self.TAMANIOCAJA / 2
                y_pixel = (self.ALTO + self.TAMANIOCAJA) - int(f * self.TAMANIOCAJA + self.TAMANIOCAJA + self.TAMANIOCAJA / 2)
                
                if self._tablero[f][c] == 1:
                    self.dibujar_ficha(self.AMARILLO, x_pixel, y_pixel)
                elif self._tablero[f][c] == 2:
                    self.dibujar_ficha(self.ROJO, x_pixel, y_pixel)
                    
        self.actualizar_cambios_de_pantalla()
    
    def _dibujar_primera_fila(self):
        pygame.draw.rect(self._pantalla, self.NEGRO, (0, 0, self.ANCHO, self.TAMANIOCAJA))
    
    def _dibujar_fondo_azul(self, col, fila):
        pygame.draw.rect(self._pantalla, self.AZUL, (col * self.TAMANIOCAJA, fila * self.TAMANIOCAJA + self.TAMANIOCAJA, self.TAMANIOCAJA, self.TAMANIOCAJA))
    
    def _dibujar_huecos_negros(self, col, fila):
        pygame.draw.circle(self._pantalla, self.NEGRO, (int(col * self.TAMANIOCAJA + self.TAMANIOCAJA / 2), int(fila * self.TAMANIOCAJA + self.TAMANIOCAJA + self.TAMANIOCAJA / 2)), self.RADIO)
    
    def dibujar_ficha(self, color, posx, posy):
        pygame.draw.circle(self._pantalla, color, (int(posx), int(posy)), self.RADIO)
    
    def actualizar_cambios_de_pantalla(self):
        pygame.display.update()

    def _crear_tablero(self):
        tablero = np.zeros((self.FILAS, self.COLUMNAS))
        return tablero
    
    def _mostrar_tablero(self):
        print(np.flipud(self._tablero))
    
    def lugar_valido(self, col):
        # Verifica si la columna no está llena (si la fila superior está vacía)
        return self._tablero[self.FILAS - 1][col] == 0

    def obtener_siguiente_fila_disponible(self, col):
        for fila in range(self.FILAS):
            if self._tablero[fila][col] == 0:
                return fila

    def soltar_pieza(self, fila, col, piece):
        self._tablero[fila][col] = piece

    def mostrar_pop_up_victoria(self, texto):
        fuente = pygame.font.SysFont("Arial", 75)
        label = fuente.render(texto, 1, self.VERDE)
        self._pantalla.blit(label, (40, 10))

    def es_ganador(self, piece):
    # Revisando las posiciones horizontales
        for c in range(self.COLUMNAS - 3):
            for r in range(self.FILAS):
                if self._tablero[r][c] == piece and self._tablero[r][c+1] == piece and self._tablero[r][c+2] == piece and self._tablero[r][c+3] == piece:
                    return True
    
    # Verificando las posiciones verticales
        for c in range(self.COLUMNAS):
            for r in range(self.FILAS - 3):
                if self._tablero[r][c] == piece and self._tablero[r+1][c] == piece and self._tablero[r+2][c] == piece and self._tablero[r+3][c] == piece:
                    return True

    # verificando diagonales positivas
        for c in range(self.COLUMNAS - 3):
            for r in range(self.FILAS - 3):
                if self._tablero[r][c] == piece and self._tablero[r+1][c+1] == piece and self._tablero[r+2][c+2] == piece and self._tablero[r+3][c+3] == piece:
                    return True 

    # verificando diagonales negativas
        for c in range(self.COLUMNAS - 3):
            for r in range(3, self.FILAS):
                if self._tablero[r][c] == piece and self._tablero[r-1][c+1] == piece and self._tablero[r-2][c+2] == piece and self._tablero[r-3][c+3] == piece:
                    return True
    
    def jugar(self):
        game_over = False
        turno = 0

        # --- BUCLE PRINCIPAL ---
        while not game_over:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                
                # Movimiento del mouse (Ficha flotante superior)
                if event.type == pygame.MOUSEMOTION:
                    self._dibujar_primera_fila()
                    posx = event.pos[0]
                    posy = int(self.TAMANIOCAJA / 2)
                    if turno == 0:
                        self.dibujar_ficha(self.AMARILLO, posx, posy)
                    else:
                        self.dibujar_ficha(self.ROJO, posx, posy)

                self.actualizar_cambios_de_pantalla()

                # Click del usuario (Soltar ficha)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self._dibujar_primera_fila()
                    
                    # --- Turno Jugador 1 ---
                    posx = event.pos[0]
                    col = int(math.floor(posx / self.TAMANIOCAJA))
                    
                    if self.lugar_valido(col):
                        fila = self.obtener_siguiente_fila_disponible(col)
                        
                        if turno == 0:
                            self.soltar_pieza(fila, col, 1)
                            if self.es_ganador(1):
                                self.mostrar_pop_up_victoria("Jugador 1 Gana!")
                                game_over = True
                        else:
                            self.soltar_pieza(fila, col, 2)
                            if self.es_ganador(2):
                                self.mostrar_pop_up_victoria("Jugador 2 Gana!")
                                game_over = True

                        # Actualizar y mostrar cambios
                        self.dibujar_tablero()
                        self._mostrar_tablero()

                        # Cambiar turno (0 o 1)
                        turno += 1 
                        turno = turno % 2

                        if game_over:
                            pygame.time.wait(3000)

# --------| Ejecucion del juego |--------
if __name__ == "__main__":
    
    conecta4 = Conecta4()
    conecta4.jugar()