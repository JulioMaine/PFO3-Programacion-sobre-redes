import socket
import threading
import time

# Parámetros de conexión del servidor
HOST = '127.0.0.1'
PORT = 65432

# Cada tarea recibida se ejecuta en un hilo independiente que actúa como worker
def procesar_tarea(conexion_cliente, direccion_cliente, datos_tarea):
    print(f"[WORKER] Procesando tarea: '{datos_tarea}' de {direccion_cliente}")
    
    # Se simula un tiempo de procesamiento para representar trabajo real
    time.sleep(2)
    respuesta = f"Tarea completada con éxito: ({datos_tarea})"
    
    try:
        conexion_cliente.sendall(respuesta.encode('utf-8'))
        print(f"[WORKER] Respuesta enviada a {direccion_cliente}")
    except Exception as e:
        print(f"[ERROR WORKER] Fallo al enviar la respuesta: {e}")
    finally:
        conexion_cliente.close()

def correr_servidor():
    socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    socket_servidor.bind((HOST, PORT))
    socket_servidor.listen()
    print(f"[SERVIDOR] Activo en {HOST}:{PORT}. Esperando conexiones entrantes.")

    try:
        while True:
            conexion_cliente, direccion_cliente = socket_servidor.accept()
            print(f"\n[SERVIDOR] Nueva conexión desde {direccion_cliente}")
            datos_tarea = conexion_cliente.recv(1024).decode('utf-8')
            
            if datos_tarea:
                hilo_worker = threading.Thread(
                    target=procesar_tarea,
                    args=(conexion_cliente, direccion_cliente, datos_tarea)
                )
                hilo_worker.start()
                print(f"[SERVIDOR] Tarea asignada al worker (Hilo: {hilo_worker.name})")
                
    except KeyboardInterrupt:
        print("\n[SERVIDOR] Cerrando el servidor.")
    finally:
        socket_servidor.close()

if __name__ == "__main__":
    correr_servidor()
