import socket
import sys
from concurrent.futures import ThreadPoolExecutor

def Probar_Puerto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.settimeout(1)

    resultado = s.connect_ex((ip,puerto))

    if resultado == 0:
        print(f"Puerto {puerto}: Abierto")
        try:
            banner = s.recv(1024)
            print(banner.decode().strip())
        except TimeoutError:
            print("No ha dicho nada")

    s.close()

def Escaner(ip, start, end):
    with ThreadPoolExecutor(max_workers=100) as jefe:
        for puerto in range(start, end):
            jefe.submit(Probar_Puerto, ip, puerto)

def main():

    if len(sys.argv) != 2 and len(sys.argv) != 4:
        sys.exit("Uso: python3 scanner.py <IP> [<Inicio> <Fin>]")

    ip = sys.argv[1]

    if len(sys.argv) == 2:
        Escaner(ip, 1, 1001)
    elif len(sys.argv) == 4:
        Escaner(ip, int(sys.argv[2]), int(sys.argv[3]) + 1)

main()
