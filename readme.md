# Sistema Cliente-Servidor con Hilos — PFO3

Implementación de un servidor TCP concurrente que distribuye tareas a workers mediante hilos, y un cliente capaz de generar múltiples peticiones en paralelo.

## Pasos para ejecutar

### Paso 1 — Obtener el repositorio

```shell
git clone https://github.com/JulioMaine/PFO3-Programacion-sobre-redes.git
```

### Paso 2 — Levantar el servidor

Abrí una terminal y ejecutá:

```shell
python servidor.py
```

### Paso 3 — Conectar el cliente

En otra terminal, ejecutá:

```shell
python cliente.py
```

El programa pedirá la cantidad de peticiones a enviar. Cada una se lanza en un hilo separado de forma concurrente.

