import socket
from datetime import datetime

def scan_ports(target, ports):
    print("-" * 50)
    print(f"Escaneando objetivo: {target}")
    print(f"Inicio: {datetime.now()}")
    print("-" * 50)

    try:
        for port in ports:
            # Creamos un socket TCP (AF_INET para IPv4, SOCK_STREAM para TCP)
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            # Definimos un timeout corto para no esperar demasiado
            s.settimeout(0.5)
            
            # connect_ex devuelve 0 si la conexión es exitosa (puerto abierto)
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[+] Puerto {port:5}: ABIERTO")
            s.close()

    except KeyboardInterrupt:
        print("\n[!] Escaneo interrumpido por el usuario.")
    except socket.gaierror:
        print("\n[!] Error: No se pudo resolver el nombre del host.")
    except socket.error:
        print("\n[!] Error: No se pudo conectar al servidor.")

    print("-" * 50)
    print("Escaneo finalizado.")

if __name__ == "__main__":
    # Puedes cambiar la IP por una de una máquina de laboratorio o '127.0.0.1'
    target_host = "scanme.nmap.org" 
    # Lista de puertos comunes para auditar
    ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 3389, 8080]
    
    scan_ports(target_host, ports_to_scan)
