from random import shuffle
class Baraja:

    def __init__(self):
        self.baraja = []
        self.cartas_mostradas = []
        palos = ["bastos", "espadas", "copas", "oros"]
        for palo in palos:
            for carta in range(1,13):
                self.baraja.append([palo, carta])

    def ver_estado_baraja(self):
        return self.baraja

    def barajado(self):
        return shuffle(self.baraja)

    def extraer_carta(self):
        if not self.baraja:
            raise IndexError("No quedan cartas en la baraja")
    
        carta_extraida = self.baraja.pop()
        self.cartas_mostradas.append(carta_extraida)
        return carta_extraida
    
    def eliminar_carta_mazo(self, carta):
        self.baraja.remove(carta)
