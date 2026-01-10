import numpy as np
import pygame
import sys
import math
import random

class Jugador:
    def __init__(self, color_ficha, nombre):
        self.COLOR_FICHA = color_ficha
        self.nombre = nombre
        self._pieza = None
    
    def dibujar_ficha(self, pantalla, posx, posy, radio):
        pygame.draw.circle(pantalla, self.COLOR_FICHA, (int(posx), int(posy)), radio)
    
    def soltar_pieza(self, tablero, fila, col):
        tablero[fila][col] = self._pieza

# --------| Variables del juego |--------
class Conecta4:
    def __init__(self, jugadores):
        # --- Atributos de Clase (Constantes) ---
        
        # Colores
        self.AZUL = (0, 0, 255)
        self.NEGRO = (0, 0, 0)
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

        self._pantalla = None
        self.tablero = None
        self._jugador_actual = None
        self._jugadores = jugadores
        self._configurar_juego()
    
    # Configuraciones 
    def _configurar_juego(self):
        self._tablero = self._crear_tablero()
        self._configurar_jugadores()
        self._iniciar_juego()
        self._configurar_pantalla()
        self.dibujar_tablero() 
    
    def _configurar_jugadores(self):
        for index, jugador in enumerate(self._jugadores):
            jugador._pieza = index + 1
        
        self._jugador_actual = random.choice(self._jugadores)
    
    def _siguiente_jugador(self):
        indice_actual = self._jugadores.index(self._jugador_actual)
        # Lógica circular con módulo (%) para listas infinitas
        siguiente_indice = (indice_actual + 1) % len(self._jugadores)
        self._jugador_actual = self._jugadores[siguiente_indice]
    
    def _iniciar_juego(self):
        pygame.init()
        pygame.font.init()
    
    def _configurar_pantalla(self):
        self._pantalla = pygame.display.set_mode(self.TAMANIO)

    # Dibujos

    def dibujar_tablero(self):
        for c in range(self.COLUMNAS):
            for f in range(self.FILAS):

                # Usamos la misma lógica que en _dibujar_huecos_negros
                x_pixel = c * self.TAMANIOCAJA + self.TAMANIOCAJA / 2
                # Antes tenías una formula invertida larga, ahora usamos la simple:
                y_pixel = f * self.TAMANIOCAJA + self.TAMANIOCAJA + self.TAMANIOCAJA / 2

                self._dibujar_fondo_azul(c, f)
                self._dibujar_huecos_negros(x_pixel, y_pixel)
                
                valor_celda = self._tablero[f][c]
                if valor_celda != 0:
                    jugador_correspondiente = self._jugadores[int(valor_celda) - 1]
                    # Pasamos los argumentos en el orden correcto
                    jugador_correspondiente.dibujar_ficha(self._pantalla, x_pixel, y_pixel, self.RADIO)
    
        self.actualizar_cambios_de_pantalla()
    
    def _dibujar_primera_fila(self):
        pygame.draw.rect(self._pantalla, self.NEGRO, (0, 0, self.ANCHO, self.TAMANIOCAJA))
    
    def _dibujar_fondo_azul(self, col, fila):
        pygame.draw.rect(self._pantalla, self.AZUL, (col * self.TAMANIOCAJA, fila * self.TAMANIOCAJA + self.TAMANIOCAJA, self.TAMANIOCAJA, self.TAMANIOCAJA))
    
    def _dibujar_huecos_negros(self, posx, posy):
        pygame.draw.circle(self._pantalla, self.NEGRO, (posx, posy), self.RADIO)
    
    def actualizar_cambios_de_pantalla(self):
        pygame.display.update()

    def _crear_tablero(self):
        tablero = np.zeros((self.FILAS, self.COLUMNAS))
        return tablero
    
    def _mostrar_tablero(self):
        print(np.flipud(self._tablero))
    
    def lugar_valido(self, col):
        # Verifica si la columna no está llena (si la fila superior está vacía)
        return self._tablero[0][col] == 0

    def obtener_siguiente_fila_disponible(self, col):
        for fila in range(self.FILAS - 1, -1, -1):
            if self._tablero[fila][col] == 0:
                return fila

    def mostrar_pop_up_victoria(self, texto):
        fuente = pygame.font.SysFont("Arial", 75)
        label = fuente.render(texto, 1, self.VERDE)
        self._pantalla.blit(label, (40, 10))

    def es_ganador(self, un_jugador):
    # Revisando las posiciones horizontales
        for c in range(self.COLUMNAS - 3):
            for r in range(self.FILAS):
                if self._tablero[r][c] == un_jugador._pieza and self._tablero[r][c+1] == un_jugador._pieza and self._tablero[r][c+2] == un_jugador._pieza and self._tablero[r][c+3] == un_jugador._pieza:
                    return True
    
    # Verificando las posiciones verticales
        for c in range(self.COLUMNAS):
            for r in range(self.FILAS - 3):
                if self._tablero[r][c] == un_jugador._pieza and self._tablero[r+1][c] == un_jugador._pieza and self._tablero[r+2][c] == un_jugador._pieza and self._tablero[r+3][c] == un_jugador._pieza:
                    return True

    # verificando diagonales positivas
        for c in range(self.COLUMNAS - 3):
            for r in range(self.FILAS - 3):
                if self._tablero[r][c] == un_jugador._pieza and self._tablero[r+1][c+1] == un_jugador._pieza and self._tablero[r+2][c+2] == un_jugador._pieza and self._tablero[r+3][c+3] == un_jugador._pieza:
                    return True 

    # verificando diagonales negativas
        for c in range(self.COLUMNAS - 3):
            for r in range(3, self.FILAS):
                if self._tablero[r][c] == un_jugador._pieza and self._tablero[r-1][c+1] == un_jugador._pieza and self._tablero[r-2][c+2] == un_jugador._pieza and self._tablero[r-3][c+3] == un_jugador._pieza:
                    return True
    
    def jugar(self):
        game_over = False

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
                    self._jugador_actual.dibujar_ficha(self._pantalla, posx, posy, self.RADIO)

                self.actualizar_cambios_de_pantalla()

                # Click del usuario (Soltar ficha)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self._dibujar_primera_fila()
                    
                    # --- Turno Jugador 1 ---
                    posx = event.pos[0]
                    col = int(math.floor(posx / self.TAMANIOCAJA))
                    
                    if self.lugar_valido(col):
                        fila = self.obtener_siguiente_fila_disponible(col)
                        
                        self._jugador_actual.soltar_pieza(self._tablero, fila, col)
                        if self.es_ganador(self._jugador_actual):
                            self.mostrar_pop_up_victoria(f"{self._jugador_actual.nombre} gana !!!")
                            game_over = True

                        # Actualizar y mostrar cambios
                        self.dibujar_tablero()
                        self._mostrar_tablero()

                        #Pasamos a siguiente jugador
                        self._siguiente_jugador()

                        if game_over:
                            pygame.time.wait(3000)

# --------| Ejecucion del juego |--------
if __name__ == "__main__":
    jugador1 = Jugador(color_ficha=(255, 255, 0) ,nombre="Jugador 1")
    jugador2 = Jugador(color_ficha=(255, 0, 0) ,nombre="Jugador 2")
    conecta4 = Conecta4(jugadores=[jugador1, jugador2])
    conecta4.jugar()