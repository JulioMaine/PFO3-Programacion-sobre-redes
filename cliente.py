import socket
import time
import random
import threading

HOST = '127.0.0.1'
PORT = 65432

num_peticiones = int(input("¿Cuántas peticiones desea enviar al servidor?: "))

def ejecutar_peticion(num_cliente, mensaje):
    socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Pequeña espera aleatoria para escalonar las conexiones
        time.sleep(random.uniform(0.1, 0.5))
        
        socket_cliente.connect((HOST, PORT))
        print(f"[CLIENTE {num_cliente}] Conectado al servidor. Enviando: '{mensaje}'")
        socket_cliente.sendall(mensaje.encode('utf-8'))
        
        respuesta = socket_cliente.recv(1024).decode('utf-8')
        print(f"[CLIENTE {num_cliente}] Respuesta del servidor: {respuesta}")
        
    except Exception as e:
        print(f"[CLIENTE {num_cliente} ERROR] No se pudo completar la conexión: {e}")
    finally:
        socket_cliente.close()

def iniciar_peticiones_concurrentes(num_peticiones):
    print(f"=== LANZANDO {num_peticiones} PETICIONES EN PARALELO ===")
    
    lista_hilos = []
    
    for i in range(num_peticiones):
        mensaje = f"Solicitud de procesamiento (ID: {i+1})"
        
        hilo = threading.Thread(target=ejecutar_peticion, args=(i+1, mensaje))
        lista_hilos.append(hilo)
        hilo.start()
        
    for hilo in lista_hilos:
        hilo.join()
        
    print("=== TODAS LAS PETICIONES FUERON PROCESADAS ===")

if __name__ == "__main__":
    iniciar_peticiones_concurrentes(num_peticiones)
