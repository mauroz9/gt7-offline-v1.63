# Cómo contribuir

1. Haz un **fork** del repositorio y crea una rama para tu cambio.
2. Abre un **Pull Request** contra `main`. El mantenedor lo revisa y lo acepta o comenta.

Nadie salvo el mantenedor puede hacer *push* al repositorio.

## Normas

- **Solo versión 01.63 (CUSA24767)**. Si portas a otra versión, crea un archivo aparte en `patches/` con su `AppVer`.
- **Cada línea del XML debe llevar un comentario** con qué hace, por qué y los **bytes originales**.
- Documenta lo que descubras en `docs/TECNICO.md` y actualiza `docs/PENDIENTES.md`.
- **No subas** archivos del juego (`eboot.bin`, *pkg*, volcados de memoria completos) ni binarios de terceros.
- **Fuera del alcance:** desbloqueo de DLC, contenido de pago, trucos de créditos y cualquier cosa del modo online. Esos PR no se aceptarán.
- Indica en el PR **cómo lo probaste**: qué salía en el registro, qué sondas usaste y qué pasa en el juego.
