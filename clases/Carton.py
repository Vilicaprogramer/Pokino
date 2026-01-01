from clases.Baraja import Baraja
from random import shuffle, choice

class Carton:

    def __init__(self):
        while True:
            self.carton = []

            baraja = Baraja()
            baraja.barajado()

            self.carton.append(self.primera_linea(baraja))
            self.carton.append(self.segunda_linea(baraja))
            self.carton.append(self.resto_filas(baraja))
            self.carton.append(self.resto_filas(baraja))
            self.carton.append(self.resto_filas(baraja))

            # ✅ VALIDACIÓN 5x5
            if (
                len(self.carton) == 5 and
                all(len(fila) == 5 for fila in self.carton)
            ):
                break
            # si no es válido, el while repite automáticamente

        # Añadir False a cada carta
        for fila in self.carton:
            for carta in fila:
                carta.append(False)


    def primera_linea(self, baraja):
        linea1 = []

        primera_carta = baraja.extraer_carta()
        linea1.append(primera_carta)

        for carta in baraja.baraja:
            if primera_carta[1] == carta[1]:
                linea1.append(carta)

        baraja.eliminar_carta_mazo(linea1[1])
        baraja.eliminar_carta_mazo(linea1[2])
        baraja.eliminar_carta_mazo(linea1[3])

        carta_final = baraja.extraer_carta()
        linea1.append(carta_final)

        shuffle(linea1)
        return linea1
    
    def segunda_linea(self, baraja):
        linea2 = []
        aleatorio = [2,3]
        num1 = choice(aleatorio)
        aleatorio.remove(num1)
        num2 = aleatorio[0]

        primera_carta = baraja.extraer_carta()
        linea2.append(primera_carta)
        if num1 == 2:
            for carta in baraja.baraja:
                if primera_carta[1] == carta[1]:
                    linea2.append(carta)
                    baraja.eliminar_carta_mazo(carta) 
                    break
        else:
            for _ in range(2):
                for carta in baraja.baraja:
                    if primera_carta[1] == carta[1]:
                        linea2.append(carta)
                        baraja.eliminar_carta_mazo(carta) 
                        break

        segunda_carta = baraja.extraer_carta()
        linea2.append(segunda_carta)
        if num2 == 2:
            for carta in baraja.baraja:
                if segunda_carta[1] == carta[1]:
                    linea2.append(carta)
                    baraja.eliminar_carta_mazo(carta) 
                    break
        else:
            for _ in range(2):
                for carta in baraja.baraja:
                    if segunda_carta[1] == carta[1]:
                        linea2.append(carta)
                        baraja.eliminar_carta_mazo(carta) 
                        break

        shuffle(linea2)
        return linea2
    
    def resto_filas(self, baraja):
        linea = []
        for i in range(5):
            carta = baraja.extraer_carta()
            linea.append(carta)
        return linea
    
    def visualizar_carton(self):
        for i in self.carton:
            print(i)