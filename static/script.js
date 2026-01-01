// Buscamos el botón por su ID
const botonIniciar = document.getElementById('btn-iniciar');

botonIniciar.addEventListener('click', function(){
    const inputNombre = document.getElementById('input-nombre').value;

    if (inputNombre.trim() === ""){
        alert("!Escribe un nombre primero¡")
        return;
    }

    fetch('/iniciar_juego', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({nombre: inputNombre}) // Convertimos a texto JSON
    })
    .then(respuesta => respuesta.json()) // Esperamos la respuesta de Flask
    .then(data => {
        // Cuando Flask responde, actulizamos la interfaz
        if (data.status === 'ok') {
            document.getElementById('nombre-display').innerText = data.nombre;
            document.getElementById('saldo-valor').innerText = data.saldo_humano;
            document.getElementById('saldo-centro').innerText = data.centro;
            document.getElementById('saldo-esquinas').innerText = data.esquinas;
            document.getElementById('saldo-estampa').innerText = data.estampa;
            document.getElementById('saldo-poker').innerText = data.poker;
            document.getElementById('saldo-full').innerText = data.full;
            document.getElementById('saldo-pokino').innerText = data.pokino;
            document.getElementById('bot1-saldo').innerText = data.saldo_jugador1;
            document.getElementById('bot2-saldo').innerText = data.saldo_jugador2;
            document.getElementById('bot3-saldo').innerText = data.saldo_jugador3;
            document.getElementById('bot4-saldo').innerText = data.saldo_jugador4;

            
           // Construimos el cartón con los datos recibidos
            generarEstructuraCarton(data.carton_inicial);
            // Cerramos el modal con la clase hidden
            document.getElementById('overlay-inicio').classList.add('hidden');

            console.log("!Nombre actualizado correctamente¡")
        }
    })
    .catch(error => console.error("Error al conectar con Flask: ", error));
})

// NUEVA FUNCIÓN PARA CREAR LA TABLA
function generarEstructuraCarton(carton) {
    const contenedor = document.getElementById('carton-humano');
    contenedor.innerHTML = ""; // Limpiamos el tapete antes de empezar

    // Recorremos los 25 elementos que envió Flask
    carton.forEach((fila) => {
        fila.forEach((carta) => {
            // 1. Creamos el elemento DIV (el recuadro)
            const recuadro = document.createElement('div');
            const palo = carta[0];
            const numero = carta[1];
            
            // 2. Le asignamos la clase CSS para que se vea como una carta
            recuadro.className = 'celda';

            // --- ESTO ES LO NUEVO ---
            // 1. Guardamos los datos de la carta dentro del propio elemento HTML
            recuadro.dataset.palo = palo;
            recuadro.dataset.numero = numero;

            // 2. Le decimos que reaccione cuando alguien haga clic
            recuadro.addEventListener('click', function() {
                marcarCartaEnServidor(this); // 'this' es el recuadro clicado
            });
            // -------------------------

            // 3. Construimos el nombre del archivo:
            // El numero debe ser String para usar padStart
            const numeroFormateado = String(numero).padStart(2, '0');
            const nombreArchivo = `${numeroFormateado}-${palo}.png`;
            
            // 4. Usamos backgroundImage colocar la carta
            recuadro.style.backgroundImage = `url('/static/img/${nombreArchivo}')`;
            recuadro.style.backgroundColor = "transparent";
            // 5. Lo metemos dentro del contenedor verde
            contenedor.appendChild(recuadro);
        });
    });
}

// Simulación de clicar en cantar carta
const botonCantarCarta = document.getElementById('btn-cantar');
const cartaActualElem = document.getElementById('carta-n');
const cartaAnterior = document.getElementById('carta-n-1');
const cartaAntepenultima = document.getElementById('carta-n-2');


botonCantarCarta.addEventListener('click', function(){
    fetch('/cantar_carta')
        .then(respuesta => respuesta.json()) // Esperamos la respuesta de Flask
        .then(data => {
        // Cuando Flask responde, actulizamos la interfaz
        if (data.status === 'ok') {
            // 1. Extraemos los datos de la tupla: ["oros", 1]
            const palo = data.carta[0];
            const numero = data.carta[1];
            // 2. Convertimos el 1 en "01" usando padStart
            // El numero debe ser String para usar padStart
            const numeroFormateado = String(numero).padStart(2, '0');
            // 3. Construimos el nombre del archivo: "01-oros.png"
            const nombreArchivo = `${numeroFormateado}-${palo}.png`;
            // Creamos la lógica de las tres últimas cartas
            if (cartaActualElem.style.backgroundImage.includes('reverso.png')) {
                // 4. Cambiamos la imagen de la carta actual
                // Usamos la ruta completa a la carpeta static/img/
                cartaActualElem.style.backgroundImage = `url('/static/img/${nombreArchivo}')`;
                // Quitamos el color de fondo para que se vea la imagen limpia
                cartaActualElem.style.backgroundColor = "transparent";
                console.log("Carta mostrada:", nombreArchivo);
                }
            else {
                // Corremos la carta a la deracha
                cartaAntepenultima.style.backgroundImage = cartaAnterior.style.backgroundImage;
                cartaAnterior.style.backgroundImage = cartaActualElem.style.backgroundImage;
                // 4. Cambiamos la imagen de la carta actual
                // Usamos la ruta completa a la carpeta static/img/
                cartaActualElem.style.backgroundImage = `url('/static/img/${nombreArchivo}')`;
                // Quitamos el color de fondo para que se vea la imagen limpia
                cartaActualElem.style.backgroundColor = "transparent";
                cartaAnterior.style.backgroundColor = "transparent";
                cartaAntepenultima.style.backgroundColor = "transparent";
                console.log("Carta mostrada:", nombreArchivo);
            }
            if (data.partida === false) {
                document.getElementById('saldo-centro').innerText = data.centro;
                document.getElementById('saldo-esquinas').innerText = data.esquinas;
                document.getElementById('saldo-estampa').innerText = data.estampa;
                document.getElementById('saldo-poker').innerText = data.poker;
                document.getElementById('saldo-full').innerText = data.full;
                document.getElementById('saldo-pokino').innerText = data.pokino;
                document.getElementById('bot1-saldo').innerText = data.saldo_jugador1;
                document.getElementById('bot2-saldo').innerText = data.saldo_jugador2;
                document.getElementById('bot3-saldo').innerText = data.saldo_jugador3;
                document.getElementById('bot4-saldo').innerText = data.saldo_jugador4;
                const continuar = confirm("¡POKINO! 🎉\n¿Quieres continuar jugando?");

                if (continuar) {
                    fetch('/continuar_partida', {
                        method: 'GET',
                        headers: {
                            'Content-Type': 'application/json'
                        }
                    })
                    .then(response => response.json())
                    .then(data => {
                        if (data.status === 'ok') {
                            document.getElementById('saldo-valor').innerText = data.saldo_humano;
                            document.getElementById('saldo-centro').innerText = data.centro;
                            document.getElementById('saldo-esquinas').innerText = data.esquinas;
                            document.getElementById('saldo-estampa').innerText = data.estampa;
                            document.getElementById('saldo-poker').innerText = data.poker;
                            document.getElementById('saldo-full').innerText = data.full;
                            document.getElementById('saldo-pokino').innerText = data.pokino;
                            document.getElementById('bot1-saldo').innerText = data.saldo_jugador1;
                            document.getElementById('bot2-saldo').innerText = data.saldo_jugador2;
                            document.getElementById('bot3-saldo').innerText = data.saldo_jugador3;
                            document.getElementById('bot4-saldo').innerText = data.saldo_jugador4;
                            // Construimos el cartón con los datos recibidos
                            generarEstructuraCarton(data.carton_inicial);
                            cartaActualElem.style.backgroundImage = "url('/static/img/reverso.png')";
                            cartaAntepenultima.style.backgroundImage = "url('/static/img/reverso.png')";
                            cartaAnterior.style.backgroundImage = "url('/static/img/reverso.png')";
                        }
                    });
                    } else {
                        window.location.href = "/";
                    }
            }
            else {
                // 5. Actualizamos la interfaz con los nuevos datos si ha habido algún cambio
                document.getElementById('saldo-centro').innerText = data.centro;
                document.getElementById('saldo-esquinas').innerText = data.esquinas;
                document.getElementById('saldo-estampa').innerText = data.estampa;
                document.getElementById('saldo-poker').innerText = data.poker;
                document.getElementById('saldo-full').innerText = data.full;
                document.getElementById('saldo-pokino').innerText = data.pokino;
                document.getElementById('bot1-saldo').innerText = data.saldo_jugador1;
                document.getElementById('bot2-saldo').innerText = data.saldo_jugador2;
                document.getElementById('bot3-saldo').innerText = data.saldo_jugador3;
                document.getElementById('bot4-saldo').innerText = data.saldo_jugador4;
                }
            }
        })
        .catch(error => console.error("Error al cantar carta:", error));
})

function marcarCartaEnServidor(elemento) {
    // Si la carta ya está marcada visualmente, no hacemos nada
    if (elemento.classList.contains('marcada')) return;

    const datosCarta = {
        palo: elemento.dataset.palo,
        numero: parseInt(elemento.dataset.numero)
    };

    fetch('/marcar_carta_humano', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(datosCarta)
    })
    .then(respuesta => respuesta.json())
    .then(data => {
        if (data.status === 'ok') {
            // Si Flask confirma que la carta es válida, ponemos el sello visual
            elemento.classList.add('marcada');
            console.log("¡Confirmado por el servidor!");
        } else {
            console.log(data.message); // Por si intenta marcar una que no ha salido
        }
    });
}

// Simular reclamar premio
const botonReclamarPremio = document.getElementById("btn-reclamar")

botonReclamarPremio.addEventListener('click', function(){
    fetch('/reclamar_premio')
        .then(respuesta => respuesta.json()) // Esperamos la respuesta de Flask
        .then(data => {
        // Cuando Flask responde, actulizamos la interfaz
        if (data.status === 'ok') {
            if (data.partida === false) {
                document.getElementById('saldo-valor').innerText = data.saldo_humano;
                document.getElementById('saldo-centro').innerText = data.centro;
                document.getElementById('saldo-esquinas').innerText = data.esquinas;
                document.getElementById('saldo-estampa').innerText = data.estampa;
                document.getElementById('saldo-poker').innerText = data.poker;
                document.getElementById('saldo-full').innerText = data.full;
                document.getElementById('saldo-pokino').innerText = data.pokino;
                const continuar = confirm("¡POKINO! 🎉\n¿Quieres continuar jugando?");

                if (continuar) {
                    fetch('/continuar_partida', {
                        method: 'GET',
                        headers: {
                            'Content-Type': 'application/json'
                        }
                    })
                    .then(response => response.json())
                    .then(data => {
                        if (data.status === 'ok') {
                            document.getElementById('saldo-valor').innerText = data.saldo_humano;
                            document.getElementById('saldo-centro').innerText = data.centro;
                            document.getElementById('saldo-esquinas').innerText = data.esquinas;
                            document.getElementById('saldo-estampa').innerText = data.estampa;
                            document.getElementById('saldo-poker').innerText = data.poker;
                            document.getElementById('saldo-full').innerText = data.full;
                            document.getElementById('saldo-pokino').innerText = data.pokino;
                            document.getElementById('bot1-saldo').innerText = data.saldo_jugador1;
                            document.getElementById('bot2-saldo').innerText = data.saldo_jugador2;
                            document.getElementById('bot3-saldo').innerText = data.saldo_jugador3;
                            document.getElementById('bot4-saldo').innerText = data.saldo_jugador4;
                            // Construimos el cartón con los datos recibidos
                            generarEstructuraCarton(data.carton_inicial);
                            cartaActualElem.style.backgroundImage = "url('/static/img/reverso.png')";
                            cartaAntepenultima.style.backgroundImage = "url('/static/img/reverso.png')";
                            cartaAnterior.style.backgroundImage = "url('/static/img/reverso.png')";
                        }
                    });
                    } else {
                        window.location.href = "/";
                    }
            }
            else {
                // 5. Actualizamos la interfaz con los nuevos datos si ha habido algún cambio
                document.getElementById('saldo-valor').innerText = data.saldo_humano;
                document.getElementById('saldo-centro').innerText = data.centro;
                document.getElementById('saldo-esquinas').innerText = data.esquinas;
                document.getElementById('saldo-estampa').innerText = data.estampa;
                document.getElementById('saldo-poker').innerText = data.poker;
                document.getElementById('saldo-full').innerText = data.full;
                document.getElementById('saldo-pokino').innerText = data.pokino;
                }
            }
        })
        .catch(error => console.error("Error al cantar carta:", error));
})