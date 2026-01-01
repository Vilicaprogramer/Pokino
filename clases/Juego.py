from clases.Baraja import Baraja
from clases.Jugador import Jugador

class Juego:
    
    def __init__(self):
        #PREMIOS
        self.centro = 0
        self.esquinas = 0
        self.estampa = 0 
        self.poker = 0
        self.full = 0 
        self.pokino = 0
        #LISTA DE JUGADORES
        j1 = Jugador("Jugador Maquina 1")
        j2 = Jugador("Jugador Maquina 2")
        j3 = Jugador("Jugador Maquina 3")
        j4 = Jugador("Jugador Maquina 4")
        self.lista_jugadores = [j1, j2, j3, j4]
        #BARAJA
        self.baraja = Baraja()
        self.cartas_sacadas = []

    def jugador_humano(self, jugador):
        self.lista_jugadores.append(jugador)
    
    def apuesta(self):
        for jugador in self.lista_jugadores:
            jugador.saldo -= 6
            self.centro += 1
            self.esquinas += 1
            self.estampa += 1 
            self.poker += 1
            self.full += 1 
            self.pokino += 1

    def verificar_carton_automatico(self, jugador):
        centro = jugador.carton.carton[2][2] == "Marcado"
        esquinas = (
            jugador.carton.carton[0][0] == "Marcado" and jugador.carton.carton[0][4] == "Marcado" and
            jugador.carton.carton[4][0] == "Marcado" and jugador.carton.carton[4][4] == "Marcado"
        )
        # Estampa Superior Izquierda (Filas 0-1, Cols 0-1)
        estampa_1 = (
            jugador.carton.carton[0][0] == "Marcado" and jugador.carton.carton[0][1] == "Marcado" and
            jugador.carton.carton[1][0] == "Marcado" and jugador.carton.carton[1][1] == "Marcado"
        )

        # Estampa Superior Derecha (Filas 0-1, Cols 3-4)
        estampa_2 = (
            jugador.carton.carton[0][3] == "Marcado" and jugador.carton.carton[0][4] == "Marcado" and
            jugador.carton.carton[1][3] == "Marcado" and jugador.carton.carton[1][4] == "Marcado"
        )

        # Estampa Inferior Izquierda (Filas 3-4, Cols 0-1)
        estampa_3 = (
            jugador.carton.carton[3][0] == "Marcado" and jugador.carton.carton[3][1] == "Marcado" and
            jugador.carton.carton[4][0] == "Marcado" and jugador.carton.carton[4][1] == "Marcado"
        )

        # Estampa Inferior Derecha (Filas 3-4, Cols 3-4)
        estampa_4 = (
            jugador.carton.carton[3][3] == "Marcado" and jugador.carton.carton[3][4] == "Marcado" and
            jugador.carton.carton[4][3] == "Marcado" and jugador.carton.carton[4][4] == "Marcado"
        )

        # Fila 1 (segunda fila) completa premio FULL
        full = (
            jugador.carton.carton[1][0] == "Marcado" and jugador.carton.carton[1][1] == "Marcado" and jugador.carton.carton[1][2] == "Marcado" and
            jugador.carton.carton[1][3] == "Marcado" and jugador.carton.carton[1][4] == "Marcado"
        )

        # POKINO (11 Posibilidades: Cualquier Línea de 5) Detiene el Juego
        # Horizontales
        pokino_h_0 = (
            jugador.carton.carton[0][0] == "Marcado" and jugador.carton.carton[0][1] == "Marcado" and 
            jugador.carton.carton[0][2] == "Marcado" and jugador.carton.carton[0][3] == "Marcado" and 
            jugador.carton.carton[0][4] == "Marcado")
        pokino_h_2 = (
            jugador.carton.carton[2][0] == "Marcado" and jugador.carton.carton[2][1] == "Marcado" and 
            jugador.carton.carton[2][2] == "Marcado" and jugador.carton.carton[2][3] == "Marcado" and 
            jugador.carton.carton[2][4] == "Marcado")
        pokino_h_3 = (
            jugador.carton.carton[3][0] == "Marcado" and jugador.carton.carton[3][1] == "Marcado" and 
            jugador.carton.carton[3][2] == "Marcado" and jugador.carton.carton[3][3] == "Marcado" and 
            jugador.carton.carton[3][4] == "Marcado")
        pokino_h_4 = (
            jugador.carton.carton[4][0] == "Marcado" and jugador.carton.carton[4][1] == "Marcado" and 
            jugador.carton.carton[4][2] == "Marcado" and jugador.carton.carton[4][3] == "Marcado" and 
            jugador.carton.carton[4][4] == "Marcado")
        # Verticales
        pokino_v_0 = (
            jugador.carton.carton[0][0] == "Marcado" and jugador.carton.carton[1][0] == "Marcado" and 
            jugador.carton.carton[2][0] == "Marcado" and jugador.carton.carton[3][0] == "Marcado" and 
            jugador.carton.carton[4][0] == "Marcado")
        pokino_v_1 = (
            jugador.carton.carton[0][1] == "Marcado" and jugador.carton.carton[1][1] == "Marcado" and 
            jugador.carton.carton[2][1] == "Marcado" and jugador.carton.carton[3][1] == "Marcado" and 
            jugador.carton.carton[4][1] == "Marcado")
        pokino_v_2 = (
            jugador.carton.carton[0][2] == "Marcado" and jugador.carton.carton[1][2] == "Marcado" and 
            jugador.carton.carton[2][2] == "Marcado" and jugador.carton.carton[3][2] == "Marcado" and 
            jugador.carton.carton[4][2] == "Marcado")
        pokino_v_3 = (
            jugador.carton.carton[0][3] == "Marcado" and jugador.carton.carton[1][3] == "Marcado" and 
            jugador.carton.carton[2][3] == "Marcado" and jugador.carton.carton[3][3] == "Marcado" and 
            jugador.carton.carton[4][3] == "Marcado")
        pokino_v_4 = (
            jugador.carton.carton[0][4] == "Marcado" and jugador.carton.carton[1][4] == "Marcado" and 
            jugador.carton.carton[2][4] == "Marcado" and jugador.carton.carton[3][4] == "Marcado" and 
            jugador.carton.carton[4][4] == "Marcado")
        # Diagonales
        pokino_d_p = (
            jugador.carton.carton[0][0] == "Marcado" and jugador.carton.carton[1][1] == "Marcado" and 
            jugador.carton.carton[2][2] == "Marcado" and jugador.carton.carton[3][3] == "Marcado" and 
            jugador.carton.carton[4][4] == "Marcado")
        pokino_d_s = (
            jugador.carton.carton[0][4] == "Marcado" and jugador.carton.carton[1][3] == "Marcado" and 
            jugador.carton.carton[2][2] == "Marcado" and jugador.carton.carton[3][1] == "Marcado" and 
            jugador.carton.carton[4][0] == "Marcado")

        # Lógica de la verificación de los premios
        if pokino_d_p or pokino_d_s or pokino_h_0 or pokino_h_2 or pokino_h_3 or pokino_h_4 or pokino_v_0 or pokino_v_1 or pokino_v_2 or pokino_v_3 or pokino_v_4:
            if self.pokino > 0:
                jugador.saldo += self.pokino
                return False
            
        if centro:
            if self.centro > 0:
                jugador.saldo += self.centro
                print(f"{jugador.nombre} ha conseguido {self.centro} puntos del premio centro")
                self.centro = 0
            

        if esquinas:
            if self.esquinas > 0:
                jugador.saldo += self.esquinas
                print(f"{jugador.nombre} ha conseguido {self.esquinas} puntos del premio esquinas")
                self.esquinas = 0

        if full:
            if self.full > 0:
                jugador.saldo += self.full
                print(f"{jugador.nombre} ha conseguido {self.full} puntos del premio full")
                self.full = 0

        if estampa_1 or estampa_2 or estampa_3 or estampa_4:
            if self.estampa > 0:
                jugador.saldo += self.estampa
                print(f"{jugador.nombre} ha conseguido {self.estampa} puntos del premio estampa")
                self.estampa = 0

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

    def verificar_premios(self, jugador):
        """
        Analiza el cartón del jugador y devuelve el premio conseguido.
        Si no hay premio, devuelve None.
        """
        carton = jugador.carton.carton
        premios_ganados = []

        # 1. Verificar "CENTRO"
        if carton[2][2] == "Marcado":
            # Si quieres que el centro solo se cobre una vez, 
            # podrías añadir un atributo 'centro_cobrado' al juego
            premios_ganados.append(f"CENTRO ({self.centro}€)")
            jugador.saldo += self.centro
            self.centro = 0 # Reiniciar bote

        # 2. Verificar "ESQUINAS"
        if (carton[0][0] == "Marcado" and carton[0][4] == "Marcado" and 
            carton[4][0] == "Marcado" and carton[4][4] == "Marcado"):
            premios_ganados.append(f"ESQUINAS ({self.esquinas}€)")
            jugador.saldo += self.esquinas
            self.esquinas = 0

        # 3. Verificar "POKINO" (Fila completa)
        for i, fila in enumerate(carton):
            if all(celda == "Marcado" for celda in fila):
                premios_ganados.append(f"POKINO en Fila {i+1} ({self.pokino}€)")
                jugador.saldo += self.pokino
                self.pokino = 0
                break # Solo un pokino por turno

        # 4. Verificar "COLUMNA" (Si tu versión tiene premio por columna)
        # ... lógica similar a la fila ...

        if premios_ganados:
            # Devolvemos un string con todos los premios para mostrar en el navegador
            return f"¡{jugador.nombre} ha ganado: {', '.join(premios_ganados)}!"
        
        return None