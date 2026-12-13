# Herramientas de diagnóstico

Funcionan con GoldHEN y **ps4debug-NG** cargado; escucha en el puerto 744. Para cargarlo, con el BinLoader de GoldHEN activado:

```
nc -w 5 IP_DE_LA_PS4 9090 < ps4debug-ng.bin
```

Guardan sus resultados en `~/tmp`.

| Script | Qué hace |
|---|---|
| `gt7parche.py` | Aplica, quita o lista parches **en caliente**, comprobando antes los bytes originales. |
| `gt7sonda.py` | Pone contadores en funciones (grupos `tienda` y `guardado`) y guarda la última ruta de JSON leída. |
| `gt7medir.py` | Lee los cronómetros de arranque (si añades al XML una cueva de medición; ver TECNICO.md). |
| `gt7estado.py` / `gt7modo.py` | Leen y cambian el estado del gestor de la partida (conectado, cargada, modo). |
| `gt7leer.py` / `gt7rango.py` | Leen una dirección o vuelcan rangos de memoria. |
| `gt7simbolos.py` | Resuelven nombres de símbolos de scripts Adhoc en memoria. |
| `gt7coches.py` | Vuelca la tabla de coches (código → `car_label`). |
| `gt7dns.py` | DNS que reenvía las consultas y las anota con su hora. Sirve para ver qué servidores consulta la PS4. |
| `gt7mem.py` | Utilidades base: lista de procesos y mapa de memoria. |
