# Guía de instalación

## Requisitos

- PS4 con **GoldHEN**. Probado en firmware **13.52** con GoldHEN 2.4b18.x.
- **Gran Turismo 7 versión 1.63, Europa (CUSA24767)** instalado. El parche usa direcciones de esa versión exacta (`AppVer="01.63"`) y no funciona en otras.
- Un ordenador en la misma red que la PS4, con **Python 3** y `curl`.
- En la PS4: **Ajustes → GoldHEN**:
  - *Server Settings*: servidor **FTP** activado (puerto 2121).
  - *Plugins*: **Enable Plugins Loader** y **Enable Game Patch Plugin** activados.

En los comandos, cambia `IP_DE_LA_PS4` por la IP de tu consola.

## 1. Subir el parche

```
curl -T patches/CUSA24767.xml ftp://IP_DE_LA_PS4:2121/data/GoldHEN/patches/xml/CUSA24767.xml
```

## 2. Activar el parche

Puedes activarlo desde el menú de parches de GoldHEN, o directamente creando su archivo de activación:

```
echo 1 > activar.txt
curl -T activar.txt ftp://IP_DE_LA_PS4:2121/data/GoldHEN/patches/settings/0x5ed0e037733b3af7.txt
```

`0x5ed0e037733b3af7` es el identificador que GoldHEN calcula para el grupo «Offline mode 1.63». Si tenías activado otro parche para CUSA24767 (por ejemplo, el de la 1.71), desactívalo.

## 3. Subir las listas de concesionarios

**Abre GT7** y espera a llegar al menú, para que exista la carpeta del juego. Después:

```
python3 herramientas/tienda/subir_tienda.py IP_DE_LA_PS4 datos/tienda_diaria.zip
```

Son 2.927 archivos (unos 98 MB) y tarda unos minutos. Van a `download0/APP_DATA`, que es almacenamiento permanente: **solo hay que hacerlo una vez**.

## 4. Comprobar

Cierra GT7 y ábrelo. GoldHEN debe mostrar **«1 Patches Applied, 40 Patch Lines Applied»**. El juego debe:

- llegar al menú en unos 13 segundos,
- no mostrar «modo sin conexión»,
- conservar la partida al cerrar y volver a abrir,
- mostrar coches en el concesionario de usados.

## Consejos

- **Haz copias de tu partida** de vez en cuando. Por FTP, copia `/user/home/<tu_usuario>/savedata/CUSA24767/`, sobre todo `sdimg_sce_sdmemory` y `sce_sdmemory.bin`.
- La **primera** vez el juego empieza sin partida, porque antes nunca había llegado a guardarla. Desde entonces guarda con normalidad.
- No hace falta cambiar el DNS ni la red de la PS4: el parche corta las esperas de red dentro del propio juego.

## Desinstalar

Borra `/data/GoldHEN/patches/settings/0x5ed0e037733b3af7.txt`, o desactiva el parche en GoldHEN.
