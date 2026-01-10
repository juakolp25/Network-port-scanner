# Network Port Scanner (Python)

## Descripción
Este es un escáner de puertos TCP básico desarrollado en Python utilizando la librería nativa `socket`. Está diseñado para realizar auditorías rápidas de red e identificar servicios expuestos en un host objetivo.

Este proyecto demuestra conocimientos fundamentales en **Networking**, protocolos **TCP/IP** y el manejo de comunicaciones a bajo nivel con sockets.

## Características
- Identificación de estados de puertos (Abierto/Cerrado).
- Manejo de excepciones (errores de host, interrupción manual).
- Timeout optimizado para escaneos rápidos.
- Lista de puertos comunes de la industria (SSH, HTTP, MySQL, RDP).

## Requisitos
- Python 3.x (No requiere librerías externas).

## Cómo usar
1. Edita el archivo para cambiar la variable `target_host` a la IP de tu laboratorio.
2. Ejecuta: `python port_scanner.py`

### Ejemplo de ejecución
![Escaneo Exitoso](scanneo_map.png)

---
*Nota: Herramienta creada con fines educativos y de auditoría ética exclusivamente.*
