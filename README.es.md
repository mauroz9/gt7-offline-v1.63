# GT7 1.63 Offline (PS4 · GoldHEN)

*[Read in English](README.md)*

Parche para jugar **Gran Turismo 7 versión 1.63 (CUSA24767, Europa)** sin conexión a los servidores, en una PS4 con **GoldHEN**, usando el *Game Patch* integrado de GoldHEN.

**Probado en:** PS4 con firmware **13.52** · GoldHEN **2.4b18.x** · GT7 **1.63** (CUSA24767, Europa).

> Proyecto para jugar **tu propia copia** cuando los servidores no están disponibles. No incluye archivos del juego, no desbloquea contenido de pago (DLC) y no sirve para el modo online.

## Qué funciona ✅

| Función | Estado |
|---|---|
| Arranque sin esperar al inicio de sesión | ✅ |
| **Arranque rápido** (de ~73 s a ~13 s), sin tocar la red de la PS4 | ✅ |
| **Guardado y carga de la partida** en local (con el guardado original del juego) | ✅ |
| Campaña: café, Circuitos del Mundo y créditos | ✅ |
| **Concesionario de usados**: listas por menú del café (menús 0–9) | ✅ |
| **Rotación diaria automática y perpetua** (usados y Leyendas, datos reales en un ciclo de 208 semanas) | ✅ |
| Compra de coches | ✅ |
| Apodo (perfil de usuario offline) | ❌ se salta con «Cerrar» |
| Concesionario de **Leyendas** y **Brand Central** | 🟡 preparado, sin probar (se desbloquean más tarde en la campaña) |

Ver la lista completa en [docs/STATUS.md](docs/STATUS.md).

## Instalación rápida

1. Copia `patches/CUSA24767.xml` a `/data/GoldHEN/patches/xml/` en la PS4.
2. Activa el parche «Offline mode 1.63» en GoldHEN.
3. Sube las listas de concesionarios (`data/dealer_lists.zip`) a la carpeta de datos del juego.

Paso a paso, con todos los comandos: **[docs/INSTALL.md](docs/INSTALL.md)**.

## Estructura

```
patches/CUSA24767.xml          parche de GoldHEN (40 líneas, versión 01.63)
data/dealer_lists.zip        2.927 listas de concesionarios (ciclo de 1.456 días + menús del café)
data/car_codes.csv             tabla código de coche -> nombre interno (car_label) de la 1.63
tools/dealers/                 generar y subir las listas de concesionarios
tools/diagnostics/             herramientas de ingeniería inversa en caliente (ps4debug): sondas, parches, lecturas
docs/                          guía, detalles técnicos, estado, comparativa con la 1.71 (en inglés)
```

## Cómo se hizo

Todo el trabajo técnico (direcciones, qué hace cada línea del parche y cómo se encontró) está en **[docs/TECHNICAL.md](docs/TECHNICAL.md)**, para que cualquiera pueda continuarlo.

## Créditos

- **Parche offline de la 1.71** de la comunidad ([jimnastic89/gt7patcher](https://github.com/jimnastic89/gt7patcher)): sirvió de referencia de qué funciones necesitan parche. Ver [docs/COMPARISON_1.71.md](docs/COMPARISON_1.71.md).
- **[GT7 Info](https://github.com/ddm999/gt7info)** (ddm999, licencia MIT-0): datos reales de concesionarios usados, Leyendas, Brand Central y menús del café.
- **[GoldHEN](https://github.com/GoldHEN/GoldHEN)** (SiSTR0) y su Game Patch.
- **[ps4debug-NG](https://github.com/Pharaoh2k/ps4debug-NG)** (Pharaoh2k): lectura y escritura de memoria en caliente.
- **[GTAdhocToolchain](https://github.com/Nenkai/GTAdhocToolchain)** (Nenkai): tabla de instrucciones de Adhoc para leer los scripts del juego en memoria.

## Contribuir

Las aportaciones se hacen con **Pull Requests**; nadie más puede hacer *push* al repositorio. Lee [CONTRIBUTING.md](CONTRIBUTING.md). La documentación técnica está en inglés.

## Licencia

Código y documentación bajo licencia MIT ([LICENSE](LICENSE)). Gran Turismo es una marca de Sony Interactive Entertainment / Polyphony Digital; este proyecto no está afiliado a ellas.
