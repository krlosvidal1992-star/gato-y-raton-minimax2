import random

class Tablero:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.tablero = [["." for _ in range(columnas)] for _ in range(filas)]
        
        # Posiciones iniciales
        self.raton = (filas-1, 0)  # ratón en esquina inferior izquierda
        self.gato = (0, columnas-1)  # gato en esquina superior derecha
        self.salida = (0, 0)  # salida en esquina superior izquierda

        # Colocar obstáculos
        self.colocar_obstaculos(20)  # cantidad de obstáculos

    def movimientos_validos(self, pos):
        """Devuelve movimientos válidos desde la posición pos"""
        f, c = pos
        posibles = [
            (f-1, c),  # arriba
            (f+1, c),  # abajo
            (f, c-1),  # izquierda
            (f, c+1)   # derecha
        ]
        validos = []
        for mf, mc in posibles:
            if 0 <= mf < self.filas and 0 <= mc < self.columnas and self.tablero[mf][mc] != "#":
                validos.append((mf, mc))
        return validos

    def pos_valida(self, pos):
        """Verifica si una posición es válida para moverse"""
        f, c = pos
        if 0 <= f < self.filas and 0 <= c < self.columnas and self.tablero[f][c] != "#":
            return True
        return False

    def colocar_obstaculos(self, cantidad):
        """Genera obstáculos sin bloquear el camino mínimo"""
        camino_seguro = self.generar_camino(self.raton, self.salida)
        puestos = 0
        while puestos < cantidad:
            f = random.randint(0, self.filas-1)
            c = random.randint(0, self.columnas-1)
            if (f,c) not in camino_seguro and (f,c) != self.gato:
                self.tablero[f][c] = "#"
                puestos += 1

    def generar_camino(self, inicio, fin):
        """Genera un camino seguro simple en L (fila luego columna)"""
        camino = []
        f, c = inicio
        f_fin, c_fin = fin

        # Subir o bajar filas
        step_f = 1 if f_fin > f else -1
        for i in range(f, f_fin + step_f, step_f):
            camino.append((i, c))

        # Mover columnas
        step_c = 1 if c_fin > c else -1
        for j in range(c, c_fin + step_c, step_c):
            camino.append((f_fin, j))

        return camino
