from game_logic import Tablero

PROFUNDIDAD = 3  # Profundidad del Minimax

def evaluar(gato, raton):
    """Evalúa la posición: distancia Manhattan negativa"""
    dist = abs(gato[0]-raton[0]) + abs(gato[1]-raton[1])
    return -dist

def minimax(gato, raton, tablero, prof, es_gato):
    if gato == raton:
        return 999 if es_gato else -999
    if prof == 0:
        return evaluar(gato, raton)
    
    if es_gato:
        mejor = -9999
        for mov in tablero.movimientos_validos(gato):
            mejor = max(mejor, minimax(mov, raton, tablero, prof-1, False))
        return mejor
    else:
        peor = 9999
        for mov in tablero.movimientos_validos(raton):
            peor = min(peor, minimax(gato, mov, tablero, prof-1, True))
        return peor

def mejor_movimiento_gato(gato, raton, tablero):
    mejor_valor = -9999
    mejor_mov = gato
    for mov in tablero.movimientos_validos(gato):
        val = minimax(mov, raton, tablero, PROFUNDIDAD, False)
        if val > mejor_valor:
            mejor_valor = val
            mejor_mov = mov
    return mejor_mov
