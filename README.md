# 🎮 Conecta 4 - Python OOP Engine

![Estado del Proyecto](https://img.shields.io/badge/Estado-En_Desarrollo-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Librería](https://img.shields.io/badge/Librería-Pygame-red)

Una implementación profesional del clásico juego de estrategia **Conecta 4**, desarrollada en Python. Este proyecto se encuentra en evolución constante, destacando por su reestructuración desde scripts funcionales hacia una arquitectura sólida de **Programación Orientada a Objetos (POO)**.

El objetivo principal es crear un motor de juego limpio, escalable y optimizado, sirviendo como demostración de buenas prácticas en ingeniería de software aplicada a videojuegos 2D.

## 🚀 Características Técnicas

* **Arquitectura Orientada a Objetos (POO):** Lógica encapsulada en la clase `Conecta4` para una gestión eficiente del estado.
* **Gestión de Matrices con NumPy:** Uso de `numpy` para la manipulación matemática del tablero y detección de victorias.
* **Motor Gráfico Pygame:** Renderizado en tiempo real con optimización de redibujado.
* **Clean Code:** Código legible y separación de responsabilidades.

## 📋 Pre-requisitos

* [Python](https://www.python.org/downloads/) (v3.x)
* [Git](https://git-scm.com/)

## 🔧 Instalación

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/LeonardoMuranodev/pygame-conecta4-engine.git](https://github.com/LeonardoMuranodev/pygame-conecta4-engine.git)
    cd TU_REPO
    ```

2.  **Crear un entorno virtual:**
    ```bash
    python -m venv juego
    .\juego\Scripts\activate  # Windows
    # source juego/bin/activate # Mac/Linux
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecutar el juego:**
    ```bash
    python main.py
    ```

## 🕹️ Controles

* **Mouse (Movimiento):** Mueve el cursor horizontalmente para elegir la columna.
* **Click Izquierdo:** Deja caer la ficha en la columna seleccionada.
* **Cerrar Ventana:** Finaliza el juego y el proceso de Python.

## 📜 Reglas del Juego

1.  **Jugadores:** 2 (Local).
2.  **Turnos:** 
    * **Jugador 1:** Fichas Amarillas (Empieza).
    * **Jugador 2:** Fichas Rojas.
3.  **Objetivo:** Ser el primero en alinear **4 fichas** del mismo color.
4.  **Direcciones de Victoria:** 
    * Horizontal (▬)
    * Vertical (▮)
    * Diagonal (⟋ o ⟍)
5.  **Empate:** Si el tablero se llena y nadie conectó 4, el juego termina (actualmente se debe reiniciar manualmente).

## 📂 Estructura del Proyecto

```text
├── main.py              # Código fuente principal (Clase Conecta4)
├── requirements.txt     # Dependencias (pygame, numpy)
├── .gitignore           # Archivos ignorados (venv, cache)
└── README.md            # Esta documentación
```

## 👤 Autor
Desarrollado por Leonardo Murano. Proyecto creado con fines educativos en Tecno 3F para demostrar lógica de programación y POO en Python.

⭐ ¡Si te sirvió este código, dale una estrella al repo!