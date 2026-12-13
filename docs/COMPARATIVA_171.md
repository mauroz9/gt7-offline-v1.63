# Comparativa con el parche offline de la 1.71

Referencia: grupo **«Offline mode»** del XML de la versión 1.71 en
[jimnastic89/gt7patcher](https://github.com/jimnastic89/gt7patcher) (`xmlpatches/CUSA24767.xml`), con 589 líneas.
Ese XML no lleva comentarios. Las funciones de la tabla se han deducido de los textos que incluyen sus rutinas
(rutas, nombres de campos y de archivos).

| Función | 1.71 (comunidad) | Este proyecto (1.63) |
|---|---|---|
| Jugar sin inicio de sesión | ✅ | ✅ |
| Guardado | ✅ sistema de guardado propio (`/gt7save…`, `.tmp`, `.bin`, `AutoSave`) | ✅ guardado **original** del juego reactivado |
| Usados y Leyendas | ✅ (`used_car_dealer`, `legend_car_dealer`, `car_parameter`, `_variant`) | ✅ con rotación diaria perpetua |
| Brand Central | ✅ catálogo en archivo (`/SYSTEM_ROOT/data/gt7offline/shop_catalog_171`) | 🟡 preparado en `shop_info` |
| Agotado y stock limitado | ✅ (`soldout_info`, `status`) | ❌ |
| Perfil offline | ✅ (`/APP_DATA/offline_profile_%08x.bin`) | ❌ |
| Fotos y Scapes | ✅ (`%s/offline_photo`, `thumb.png`, `image/png`, `image/jpeg`, `ScapesProject`) | ❌ |
| Diseños y decoraciones | ✅ (`author_`, `modelCode`, `custom_`, `name_`, `#STYLWD1`, `CARCTRY`, `#TNR%d`) | ❌ |
| Historial de *workout* | ✅ (`workout_history`) | ❌ |
| Arranque rápido | ? | ✅ (~13 s) |
| Desbloqueo de DLC | grupos aparte | ❌ fuera del alcance de este proyecto |

## Diferencias de enfoque

- La 1.71 **sustituye** sistemas enteros (guardado, perfil, fotos) por implementaciones propias que escriben archivos en la PS4.
- Este proyecto **reactiva los sistemas originales** del juego, que ya guardan en local (el guardado del *BatchQueue* y las listas locales de los concesionarios), y alimenta con archivos JSON lo que antes venía del servidor. Así el parche es pequeño (40 líneas) y fácil de entender.
- Las direcciones **no son compatibles** entre versiones: cada función hay que localizarla de nuevo en la 1.63.
