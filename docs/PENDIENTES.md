# Objetivos y pendientes

## Cumplidos ✅

- [x] El juego no se queda esperando al inicio de sesión (`MLoginUser::isOnline`).
- [x] Guardado y carga local de la partida (gestor *BatchQueue* en modo 4, «datos locales»).
- [x] Arranque rápido: de ~73 s a ~13 s, cortando las esperas de PSN y de red desde el juego.
- [x] Concesionario de usados con listas locales (`/APP_DATA`).
- [x] Listas por menú del café (menús 0–9, `CC_10`…`CC_19`), con datos reales.
- [x] Rotación diaria **automática y perpetua** de usados y Leyendas (ciclo de 1.456 días con datos reales).
- [x] Compra de coches.
- [x] Circuitos del Mundo: carreras y cobro de créditos.

## Por probar 🟡

- [ ] **Concesionario de Leyendas**: datos preparados en `shop_info_AAAAMMDD.json`; se desbloquea más adelante en la campaña.
- [ ] **Brand Central**: catálogo completo de 297 coches preparado; se desbloquea más adelante.
- [ ] Paso de las listas fijas a la rotación diaria al llegar al **menú 10** (`CC_20`).
- [ ] Comprobar si el número de lista sigue la regla `CC_<10 + menú>` en todos los menús (comprobado en el menú 1).

## Pendientes ❌ (la 1.71 de la comunidad los parchea, ver COMPARATIVA_171.md)

- [ ] Avisos de **«stock limitado»** y **«agotado»** (`soldout_info`: `status` + `car_label`; falta conocer los valores de `status`). Por ahora los agotados no aparecen.
- [ ] **Scapes y fotos**: guardar fotos y miniaturas.
- [ ] **GT Auto**: guardar diseños (*liveries*), decoraciones y estilos.
- [ ] **Perfil offline**.
- [ ] Reto diario de distancia (**workout**).
- [ ] Regalos, tickets de ruleta e invitaciones de marcas.
- [ ] Campo de apodo online en Circuitos del Mundo: parpadea y no abre el teclado (se puede cerrar y seguir).
- [ ] Mensaje de depuración «test sarah» que sale en algún momento de la campaña.
