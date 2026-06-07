# Sistema Cliente-Servidor con Hilos — PFO3

Implementación de un servidor TCP concurrente que distribuye tareas a workers mediante hilos, y un cliente capaz de generar múltiples peticiones en paralelo.

## Requisitos

- Python 3.10 o superior
- No requiere librerías externas

## Pasos para ejecutar

### Paso 1 — Obtener el repositorio

```shell
git clone https://github.com/marcelonj/pfo3_programacion_sobre_redes.git
cd pfo3_programacion_sobre_redes
```

### Paso 2 — Levantar el servidor

Abrí una terminal y ejecutá:

```shell
python3 server.py
```

El servidor quedará escuchando en `127.0.0.1:65432` hasta que se interrumpa con `Ctrl+C`.

### Paso 3 — Conectar el cliente

En otra terminal, ejecutá:

```shell
python3 client.py
```

El programa pedirá la cantidad de peticiones a enviar. Cada una se lanza en un hilo separado de forma concurrente.

## Cómo funciona

- El **servidor** acepta conexiones entrantes en un loop. Por cada tarea recibida, crea un hilo worker que la procesa de forma independiente.
- El **cliente** genera N hilos simultáneos, cada uno con su propio socket, que se conectan y envían una tarea al servidor.
