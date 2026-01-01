from clases.Jugador import Jugador
from clases.Juego import Juego
from clases.Carton import Carton
from clases.Baraja import Baraja
from flask import Flask, render_template, request, jsonify
import json
import os
from functions.utils import *

DB_PATH = 'partida.json'

def guardar_estado(datos):
    with open(DB_PATH, 'w') as f:
        json.dump(datos, f, indent=4)

def cargar_estado():
    if not os.path.exists(DB_PATH):
        return None
    with open(DB_PATH, 'r') as f:
        return json.load(f)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/iniciar_juego', methods=['POST'])
def iniciar_juego():
    partida = Juego()
    datos = request.json
    nombre_recibido = datos.get('nombre', 'Jugador Desconocido')
    jugador_humano = Jugador(nombre_recibido, automatico= False)
    partida.jugador_humano(jugador_humano)
    estructura_carton = jugador_humano.carton
    partida.baraja.barajado()
    partida.apuesta()

    datos_json = {
                "baraja": partida.baraja.baraja, 
                "cartas_cantadas": partida.cartas_sacadas,
                "botes": {
                    "centro": partida.centro,
                    "esquinas": partida.esquinas,
                    "estampa": partida.estampa,
                    "poker": partida.poker,
                    "full": partida.full,
                    "pokino": partida.pokino
                },
                "jugadores": [
                    {"nombre": partida.lista_jugadores[4].nombre, "saldo": partida.lista_jugadores[4].saldo, "carton": partida.lista_jugadores[4].carton.carton},
                    {"nombre": partida.lista_jugadores[0].nombre, "saldo": partida.lista_jugadores[0].saldo, "carton": partida.lista_jugadores[0].carton.carton},
                    {"nombre": partida.lista_jugadores[1].nombre, "saldo": partida.lista_jugadores[1].saldo, "carton": partida.lista_jugadores[1].carton.carton},
                    {"nombre": partida.lista_jugadores[2].nombre, "saldo": partida.lista_jugadores[2].saldo, "carton": partida.lista_jugadores[2].carton.carton},
                    {"nombre": partida.lista_jugadores[3].nombre, "saldo": partida.lista_jugadores[3].saldo, "carton": partida.lista_jugadores[3].carton.carton}
                ]
                }
    
    guardar_estado(datos_json)

    return jsonify({
        "status": "ok",
        "nombre": nombre_recibido,
        "carton_inicial": estructura_carton.carton,
        "saldo_humano": partida.lista_jugadores[4].saldo,
        "saldo_jugador1": partida.lista_jugadores[0].saldo,
        "saldo_jugador2": partida.lista_jugadores[1].saldo,
        "saldo_jugador3": partida.lista_jugadores[2].saldo,
        "saldo_jugador4": partida.lista_jugadores[3].saldo,
        "centro": partida.centro,
        "esquinas": partida.esquinas,
        "estampa": partida.estampa,
        "poker": partida.poker,
        "full": partida.full,
        "pokino": partida.pokino,
        "partida": True
    })

@app.route('/cantar_carta', methods=['GET'])
def cantar_carta():
    # 1. Traemos la partida del JSON
    estado = cargar_estado()
    # 2. Lógica de la baraja
    baraja = estado["baraja"]
    if not baraja:
        return jsonify({"status": "error", "message": "No hay más cartas"})
    carta_sacada = baraja.pop()
    estado["cartas_cantadas"].append(carta_sacada)
    # 3. VERIFICACIÓN: ¿Alguien tiene esta carta?
    jugadores = estado["jugadores"]
    for jugador in jugadores[1:]:
        carton = jugador["carton"]
        for fila in carton:
            for carta in fila:
                if carta_sacada[0] == carta[0] and carta_sacada[1] == carta[1]:
                    carta[2] = True
    # 4. Verificar si los bots tienen premios y modificar los botes y los saldos en caso de premio
    botes = estado["botes"]
    for jugador in jugadores[1:]:
        premios = verificar_carton_automatico(jugador["carton"])
        for nombre_premio, activo in zip(botes.keys(), premios):
            if activo and nombre_premio == "pokino":
                jugador["saldo"] += botes[nombre_premio]
                botes[nombre_premio] = 0
                guardar_estado(estado)
                return jsonify({
                    "status": "ok",
                    "carta": carta_sacada,
                    "saldo_humano": estado["jugadores"][0]["saldo"],
                    "saldo_jugador1": estado["jugadores"][1]["saldo"],
                    "saldo_jugador2": estado["jugadores"][2]["saldo"],
                    "saldo_jugador3": estado["jugadores"][3]["saldo"],
                    "saldo_jugador4": estado["jugadores"][4]["saldo"],
                    "centro": estado["botes"]["centro"],
                    "esquinas": estado["botes"]["esquinas"],
                    "estampa": estado["botes"]["estampa"],
                    "poker": estado["botes"]["poker"],
                    "full": estado["botes"]["full"],
                    "pokino": estado["botes"]["pokino"],
                    "partida": False
                })
            elif activo:
                jugador["saldo"] += botes[nombre_premio]
                botes[nombre_premio] = 0
    
    # 5. Guardamos el nuevo estado (con una carta menos en el mazo)
    guardar_estado(estado)

    return jsonify({
        "status": "ok",
        "carta": carta_sacada,
        "saldo_humano": estado["jugadores"][0]["saldo"],
        "saldo_jugador1": estado["jugadores"][1]["saldo"],
        "saldo_jugador2": estado["jugadores"][2]["saldo"],
        "saldo_jugador3": estado["jugadores"][3]["saldo"],
        "saldo_jugador4": estado["jugadores"][4]["saldo"],
        "centro": estado["botes"]["centro"],
        "esquinas": estado["botes"]["esquinas"],
        "estampa": estado["botes"]["estampa"],
        "poker": estado["botes"]["poker"],
        "full": estado["botes"]["full"],
        "pokino": estado["botes"]["pokino"],
        "partida": True
    })

@app.route('/marcar_carta_humano', methods=['POST'])
def marcar_carta_humano():
    datos = request.json
    # 1. Preparar la carta (aseguramos que numero sea entero)
    palo = datos.get('palo')
    numero = int(datos.get('numero'))
    carta_para_verificar = [palo, numero]

    # 2. Traer el estado
    estado = cargar_estado()
    if not estado:
        return jsonify({"status": "error", "message": "No hay partida"}), 400

    jugador_humano = estado["jugadores"][0]

    # 3. VERIFICACIÓN 1: ¿Ha salido ya de la baraja?
    if carta_para_verificar in estado["cartas_cantadas"]:
        
        # 4. VERIFICACIÓN 2: ¿Realmente el humano tiene esa carta en su cartón?
        carton = jugador_humano["carton"]
        for fila in carton:
            for carta in fila:
                if carta_para_verificar[0] == carta[0] and carta_para_verificar[1] == carta[1]:
                    carta[2] = True
            
        # 5. Guardamos y respondemos éxito
        guardar_estado(estado)
        return jsonify({"status": "ok"})
    else:
        return jsonify({"status": "error", "message": "Esa carta no está en tu cartón"}), 400
    

@app.route('/reclamar_premio', methods=['GET'])
def reclamar_premio():
    # 1. Traer el estado
    estado = cargar_estado()
    if not estado:
        return jsonify({"status": "error", "message": "No hay partida"}), 400
    # 2. Verificar si los bots tienen premios y modificar los botes y los saldos en caso de premio
    botes = estado["botes"]
    jugador_humano = estado["jugadores"][0]
    premios = verificar_carton_automatico(jugador_humano["carton"])
    for nombre_premio, activo in zip(botes.keys(), premios):
        if activo and nombre_premio == "pokino":
            jugador_humano["saldo"] += botes[nombre_premio]
            botes[nombre_premio] = 0
            guardar_estado(estado)
            return jsonify({
                "status": "ok",
                "saldo_humano": estado["jugadores"][0]["saldo"],
                "centro": estado["botes"]["centro"],
                "esquinas": estado["botes"]["esquinas"],
                "estampa": estado["botes"]["estampa"],
                "poker": estado["botes"]["poker"],
                "full": estado["botes"]["full"],
                "pokino": estado["botes"]["pokino"],
                "partida": False
            })
        elif activo:
            jugador_humano["saldo"] += botes[nombre_premio]
            botes[nombre_premio] = 0
    
    # 5. Guardamos el nuevo estado (con una carta menos en el mazo)
    guardar_estado(estado)

    return jsonify({
        "status": "ok",
        "saldo_humano": estado["jugadores"][0]["saldo"],
        "centro": estado["botes"]["centro"],
        "esquinas": estado["botes"]["esquinas"],
        "estampa": estado["botes"]["estampa"],
        "poker": estado["botes"]["poker"],
        "full": estado["botes"]["full"],
        "pokino": estado["botes"]["pokino"],
        "partida": True
    })

@app.route('/continuar_partida', methods=['GET'])
def continuar_partida():
    # 1. Traer el estado
    estado = cargar_estado()
    if not estado:
        return jsonify({"status": "error", "message": "No hay partida"}), 400
    # 2. Modificamos los datos de la partida
    botes = estado["botes"]
    jugadores = estado["jugadores"]
    # 2.1 Nueva baraja barajada
    baraja = Baraja()
    baraja.barajado()
    estado["baraja"] = baraja.baraja
    # 2.2 Rellenamos los botes con nuevas apuestas
    for bote in botes.keys():
        botes[bote] += 5
    # 2.3 Eliminamos de los saldos dinero apostado y generamos un nuevo cartón
    for jugador in jugadores:
        jugador["saldo"] -= 6
        carton = Carton()
        jugador["carton"] = carton.carton
    # 2.4 Vaciamos las cartas sacadas
    estado["cartas_cantadas"] = []
    # 3. Guardamos el nuevo estado (con una carta menos en el mazo)
    guardar_estado(estado)

    return jsonify({
        "status": "ok",
        "carton_inicial": estado["jugadores"][0]["carton"],
        "saldo_humano": estado["jugadores"][0]["saldo"],
        "saldo_jugador1": estado["jugadores"][1]["saldo"],
        "saldo_jugador2": estado["jugadores"][2]["saldo"],
        "saldo_jugador3": estado["jugadores"][3]["saldo"],
        "saldo_jugador4": estado["jugadores"][4]["saldo"],
        "centro": estado["botes"]["centro"],
        "esquinas": estado["botes"]["esquinas"],
        "estampa": estado["botes"]["estampa"],
        "poker": estado["botes"]["poker"],
        "full": estado["botes"]["full"],
        "pokino": estado["botes"]["pokino"],
        "partida": True
    })

if __name__ == '__main__':
    app.run(debug=True)