# Escáner de puertos

Escáner de puertos TCP escrito en Python, sin librerías externas. Lo he creado para entender cómo funcionan por dentro herramientas como Nmap.

## Qué hace

- Detecta puertos TCP abiertos.
- Escanea los puertos del 1 al 1000 o el rango que elijas.
- Usa 100 hilos para comprobar varios puertos a la vez.
- Muestra el banner del servicio, si lo envía al conectar.

## Uso

```bash
python3 scanner.py <IP>
python3 scanner.py <IP> <inicio> <fin>
```

Ejemplo:

```text
$ python3 scanner.py 127.0.0.1 600 700
Puerto 631: Abierto
No ha dicho nada
```

## Limitaciones

- No escanea puertos UDP.
- No distingue entre puertos cerrados y filtrados.
- No identifica servicios que esperan a que el cliente hable primero, como HTTP.

## Qué he aprendido

- Cómo funciona el saludo TCP y qué indica cada respuesta.
- Por qué cada puerto necesita su propio socket: al reutilizar uno, el escáner daba por abierto el 632, que estaba cerrado.
- Que los errores dentro de un hilo pueden pasar desapercibidos si no se controlan.

## Aviso legal

Proyecto educativo. Úsalo solo en equipos propios o con autorización expresa.
