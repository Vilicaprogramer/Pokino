def verificar_carton_automatico(carton):
    premio_centro, premio_esquinas, premio_estampa, premio_poker, premio_full, premio_pokino = False, False, False, False, False, False 

    centro = carton[2][2][2] == True

    esquinas = (
        carton[0][0][2] == True and carton[0][4][2] == True and
        carton[4][0][2] == True and carton[4][4][2] == True
    )

    # Estampa Superior Izquierda
    estampa_1 = (
        carton[0][0][2] == True and carton[0][1][2] == True and
        carton[1][0][2] == True and carton[1][1][2] == True
    )

    # Estampa Superior Derecha
    estampa_2 = (
        carton[0][3][2] == True and carton[0][4][2] == True and
        carton[1][3][2] == True and carton[1][4][2] == True
    )

    # Estampa Inferior Izquierda
    estampa_3 = (
        carton[3][0][2] == True and carton[3][1][2] == True and
        carton[4][0][2] == True and carton[4][1][2] == True
    )

    # Estampa Inferior Derecha
    estampa_4 = (
        carton[3][3][2] == True and carton[3][4][2] == True and
        carton[4][3][2] == True and carton[4][4][2] == True
    )

    # FULL (segunda fila)
    full = (
        carton[1][0][2] == True and carton[1][1][2] == True and
        carton[1][2][2] == True and carton[1][3][2] == True and
        carton[1][4][2] == True
    )

    # POKINO horizontales
    pokino_h_0 = (
        carton[0][0][2] == True and carton[0][1][2] == True and 
        carton[0][2][2] == True and carton[0][3][2] == True and 
        carton[0][4][2] == True
    )
    pokino_h_2 = (
        carton[2][0][2] == True and carton[2][1][2] == True and 
        carton[2][2][2] == True and carton[2][3][2] == True and 
        carton[2][4][2] == True
    )
    pokino_h_3 = (
        carton[3][0][2] == True and carton[3][1][2] == True and 
        carton[3][2][2] == True and carton[3][3][2] == True and 
        carton[3][4][2] == True
    )
    pokino_h_4 = (
        carton[4][0][2] == True and carton[4][1][2] == True and 
        carton[4][2][2] == True and carton[4][3][2] == True and 
        carton[4][4][2] == True
    )

    # Verticales
    pokino_v_0 = (
        carton[0][0][2] == True and carton[1][0][2] == True and 
        carton[2][0][2] == True and carton[3][0][2] == True and 
        carton[4][0][2] == True
    )
    pokino_v_1 = (
        carton[0][1][2] == True and carton[1][1][2] == True and 
        carton[2][1][2] == True and carton[3][1][2] == True and 
        carton[4][1][2] == True
    )
    pokino_v_2 = (
        carton[0][2][2] == True and carton[1][2][2] == True and 
        carton[2][2][2] == True and carton[3][2][2] == True and 
        carton[4][2][2] == True
    )
    pokino_v_3 = (
        carton[0][3][2] == True and carton[1][3][2] == True and 
        carton[2][3][2] == True and carton[3][3][2] == True and 
        carton[4][3][2] == True
    )
    pokino_v_4 = (
        carton[0][4][2] == True and carton[1][4][2] == True and 
        carton[2][4][2] == True and carton[3][4][2] == True and 
        carton[4][4][2] == True
    )

    # Diagonales
    pokino_d_p = (
        carton[0][0][2] == True and carton[1][1][2] == True and 
        carton[2][2][2] == True and carton[3][3][2] == True and 
        carton[4][4][2] == True
    )
    pokino_d_s = (
        carton[0][4][2] == True and carton[1][3][2] == True and 
        carton[2][2][2] == True and carton[3][1][2] == True and 
        carton[4][0][2] == True
    )

    if (pokino_d_p or pokino_d_s or pokino_h_0 or pokino_h_2 or
        pokino_h_3 or pokino_h_4 or pokino_v_0 or pokino_v_1 or
        pokino_v_2 or pokino_v_3 or pokino_v_4):
        premio_pokino = True
        
    if centro:
        premio_centro = True

    if esquinas:
        premio_esquinas = True

    if full:
        premio_full = True

    if estampa_1 or estampa_2 or estampa_3 or estampa_4:
        premio_estampa = True

    return premio_centro, premio_esquinas, premio_estampa, premio_poker, premio_full, premio_pokino


    """ def verificar_poker(self):
        # Diccionario para contar cuántas cartas de cada número están marcadas
        conteos = {}
        for f in range(5):
            for c in range(5):
                if self.marcado[f][c]: # Si está marcada
                    numero = self.carton[f][c][1] # Obtenemos el número de la tupla
                    conteos[numero] = conteos.get(numero, 0) + 1
        
        # Si algún número se ha marcado 4 veces, hay Póker
        for numero in conteos:
            if conteos[numero] >= 4:
                return True
        return False """

