# Detalles técnicos

Todas las direcciones son de `eboot.bin` **01.63 (CUSA24767)** con base **0x400000**, la misma convención que usa el Game Patch de GoldHEN. En ejecución, el juego se carga en 0x400000 sin ASLR, así que coinciden con las de memoria.

## Método de trabajo

1. **Análisis estático** del `eboot.bin` descifrado: cadenas, referencias `lea` RIP-relativas, relocalizaciones SCE (`DT_SCE_RELA`) y tablas de reflexión de Polyphony. Los métodos que exponen a los scripts (clase, método, *thunk* e implementación) están en `docs/analisis/metodos_1.63.tsv`.
2. **Registro propio del juego**: `/mnt/sandbox/CUSA24767_000/download0/APP_DATA/logs/archived.log`. Muestra los scripts Adhoc (`gt7/...ad`, `.swift`) con su número de línea.
3. **Scripts en memoria**: el juego carga los scripts como objetos (uno por instrucción) con su línea y su opcode (`opcode | línea << 8`). Los opcodes son los de GTAdhocToolchain (`InstructionBase.cs`) y los símbolos son `std::string` en `objeto + 8`. Así se leyó `CheckLoginStatus` (`PlayerStatusControl.swift`, líneas 1057–1071).
4. **ps4debug-NG** (puerto 744) para leer y escribir memoria en caliente:
   - **Sondas**: contadores en la entrada de funciones. Están en `herramientas/diagnostico/gt7sonda.py`.
   - **Parches en caliente**: `gt7parche.py`.
   - **Cronómetros** con `rdtsc` alrededor de las importaciones: `gt7medir.py`.
5. **Importaciones**: los NID se calculan con `base64(SHA1(nombre + 518D64A635DED8C1E6B039B1C3E55230)[:8])`. Se buscan en `DT_SCE_SYMTAB` / `DT_SCE_JMPREL`, y los *stubs* PLT (`ff 25 rel32`) se localizan por su GOT.

Huecos libres usados para código y datos nuevos:

- **Código:** del final del segmento de texto hasta el final de su página, de `0x4eaabf8` a `0x4eac000`.
- **Datos:** del final de `.bss` hasta el final de su página, de `0x6babdd0` a `0x6bac000`.

## 1. Sesión y modo local

| Dirección | Cambio | Motivo |
|---|---|---|
| `0x38667f0` | `xor eax,eax; ret` | `MBatchManagerBehavior::IsOffline` → falso (scripts). |
| `0x3866870` | `mov al,1; ret` | `IsUseLocalData` → verdadero. |
| `0x3866890` | `xor eax,eax; ret` | `IsUseServerData` → falso. |
| `0x3866950` | `mov al,1; ret` | `MBatchManagerBehavior::IsOnline` → verdadero. |
| `0x3b96430` | `mov al,1; ret` | `PlayerStatus::MSystemBehavior::IsOnline` → verdadero: quita el aviso «modo sin conexión». |
| `0x2f771d0` | `mov al,1; ret` | **`MLoginUser::isOnline`**. Es lo que decide `CheckLoginStatus` (`userOnline = Bool(Player.login_util.isOnline())`). Sin este cambio, el juego llama a `makeSureLogin` y se queda reintentando, y el concesionario no carga. |

## 2. Guardado local (gestor *BatchQueue*)

Objeto gestor: puntero en `0x6b828a8`. Campos: `+0x11` conectado, `+0x12` partida cargada, `+0x13` parar, `+0x14` modo (0 o -1 sin conexión, 4 datos locales, 5 o más servidor), `+0x18` petición de reinicio.

Cómo funciona: los cambios de la partida se registran con `EnterBatch`/`LeaveBatch`. El registro se crea en `0x1a572d0`, se mete en la cola en `0x1a573b0`, el hilo del gestor lo aplica (`0x1a5be70`) y lo escribe en disco (`0x1a6b090` → `0x1a69fb0`). Todo eso exigía «conectado con modo > 0».

| Dirección | Cambio | Motivo |
|---|---|---|
| `0x1a5d4b6` | `ffffffff` → `04000000` | En la rama offline del arranque, el modo pasa a 4 en vez de -1. |
| `0x1a5ef49` | `jne` → `jmp` | El hilo del gestor sigue vivo aunque la inicialización diga «no conectado». |
| `0x1a572e6` | `74 06` → `90 90` | Crear el registro de cambios sin exigir «conectado». |
| `0x1a576d9` | `74 73` → `90 90` | Ídem, en la función gemela. |
| `0x1a573c3` | `74 46` → `90 90` | Meter el registro en la cola sin exigir «conectado». |
| `0x1a5efc4` | `je` → `jmp` | El bucle del hilo ignora la petición de reinicio (`+0x18`). |
| `0x1a57990` | `ret` | Anula «reiniciar el sistema de guardado». Salta, por ejemplo, con `BatchQueue::pop() sequence does not increment by one` al cargar una partida, y paraba el hilo con el modo a 0. |

Carga: `ReadSaveData` (`0x1a688e0`) devuelve -1 si el bloque está vacío, 0 si falla pero sigue, 1 si es una partida nueva y 2 si la carga ha ido bien. La rama offline del arranque (`BatchQueue::init offline LoadSaveData`) ya carga la partida local.

## 3. Arranque rápido

Causa: con un DNS que bloquea PSN respondiendo `0.0.0.0`, el sistema se queda intentando conectar, y el juego **esperaba a que el estado de PSN se aclarase** consultando `sceNpGetState`. La prueba se hizo con un DNS que falla al instante (13 s) y con cronómetros en 16 funciones de PSN (solo `sceNpTrophyRegisterContext` tarda, unos 3,3 s, y es normal).

| *Stub* | Función | Cambio |
|---|---|---|
| `0x3d471d0` | `sceNpGetState` | **`*state = 1` (sesión cerrada); `return 0`**. Es el cambio clave. |
| `0x3d46e90` | `sceNetResolverStartNtoa` | `return 0x804101e6` |
| `0x3d46910` | `sceHttpSendRequest` | `return 0x804101e6` |
| `0x3d470f0` | `sceNpCheckNpAvailabilityA` | `return 0x80550006` |
| `0x3d47000` / `0x3d47010` | `sceNpAuthGetAuthorizationCodeA` / `V3` | `return 0x80550006` |
| `0x3d47020` / `0x3d47030` | `sceNpAuthGetIdTokenA` / `V3` | `return 0x80550006` |
| `0x3d47040` / `0x3d47270` | `sceNpAuthPollAsync` / `sceNpPollAsync` | `return 0x80550006` |
| `0x3d47110` | `sceNpCheckPlus` | `return 0x80550006` |
| `0x3d48850` / `0x3d48bb0` / `0x3d48840` | `sceNpWebApiSendRequest2` / `sceNpWebApi2SendRequest` / `sceNpWebApiSendMultipartRequest2` | `return 0x80550006` |
| `0x3d46f70` | `sceNetCtlGetNatInfo` | `return 0x80414104` |
| `0x3d48cb0` | `sceNpSessionSignalingActivateUser` | `return 0x80550006` |

Sin `sceNpGetState`, los demás cambios solo bajaban el arranque a unos 39 s. Se mantienen porque evitan tráfico y esperas innecesarias.

## 4. Concesionarios

La petición de tienda (`0x3c241c0`) recibe `(tienda, callback, local, nombre)`. Las tiendas son 0 usados, 1 leyendas, 2 Brand Central y 0x10 `shop_info`. Con `local=1`, el juego no descarga nada: lee un JSON local por su ruta (`pjson ReadFile`, `0xf9d4a0`).

| Dirección | Cambio | Motivo |
|---|---|---|
| `0x395b1e7` | `call 0x38e4690` → `xor eax,eax` | Petición suelta de usados: siempre en local. |
| `0x3953e29` | ídem | Petición múltiple (`GetCarItemListsAsync`, la que usa la pantalla). |
| `0x395b0bd` | `xor r13d,r13d` → `mov r13b,1` | Leyendas y Brand Central sueltas: en local. |
| `0x3954573` | `xor edx,edx` → `mov dl,1` | `shop_info`: en local. |
| `0x4692290` | `carshop/%s/19700101.json` → `/APP_DATA/%s_19700101.json` | Lista genérica. |
| `0x46922b0` | `carshop/%s/%s.json` → `/APP_DATA/%s_%s.json` | Listas con nombre: `BeforeMB601`, `CC_<n>`. |
| `0x46922d0` | `%s/%4d%02d%02d.json` → `/APP_DATA/%s_%4d%02d%02d.json` | Listas con fecha. |

Cómo elige lista el juego (`0x395af60` / `0x3953e00`):

- `0x38e4690` falso → si `0x38e9480` es verdadero, usa `BeforeMB601`;
- si no, si `0x38e9270` es verdadero, usa `CC_<n>`;
- si no, usa la genérica.

Comprobado: **menú 1 del café = `CC_11`**, así que la regla es `CC_<10 + menú>`.

Al procesar `shop_info`, el juego lee las secciones `used_car_dealer`, `legend_car_dealer` y `brand_central_dealer`, y **todas tienen que existir**. Si falta alguna, intenta leer la lista de coches de un objeto vacío (acceso a memoria nula) y el juego se cierra. Además, `shop_info` solo se pide si la lista de usados se leyó bien.

### Formato de la lista

```json
{"online_car_shop": {"cars": [
  {"id": 1, "is_new": false, "is_hot": false, "is_pick": false, "fluctuations": 0,
   "price": 13000, "rarity": 0, "discount_price": 0,
   "car_parameter": {"car_label": "fit_hybrid_14", "basic_info": {"variation": 0}}}
]}}
```

- `car_parameter` lo interpreta `0x25a2930`, que exige `car_label` (debe existir en la tabla de coches) y `basic_info` (objeto). Si un coche no es válido, **se descarta la lista entera**.
- Opcionales vistos en el lector: `generic_banner`, `special_banner`, `discount`, `brands`, `car_delivery_stage`, `soldout_info` (`{"status": n, "car_label": "..."}`), `fluctuations`, `rarity`.
- Tabla código → `car_label`: en memoria, el puntero del vector está en `0x61ac598`, con entradas de 0x208 bytes (código en `+0` y puntero al nombre en `+8`). La tabla extraída está en `datos/codigo_label.csv`.

## 5. Rotación diaria perpetua

- **Cueva `0x4eab000`**, llamada desde `0x3c24616`, en el generador de rutas `0x3c245f0`. Si la lista local no tiene nombre o es `CC_20` o mayor (menú 10 en adelante), usa la ruta **con fecha** en lugar de la de nombre. Así, a partir del menú 10, los usados rotan cada día como en el juego original.
- **Cueva `0x4eab060`**, llamada desde `0x3c2464d`. El juego calcula el **día juliano** (días desde el año 4713 a. C.; por eso suma 12 h antes) y lo pasa a `0x3471b90`, que lo convierte en fecha. La cueva lo transforma en un día dentro de un ciclo de **1.456 días (208 semanas)**, que empieza en el día juliano **2459930 (16/12/2022)**:
  `dia = S + ((dia - S + 1456*20) mod 1456)`.
  Las fechas del ciclo, del 16/12/2022 al 10/12/2026, tienen rotaciones **reales** de GT7 Info. El ciclo se repite indefinidamente y conserva el día de la semana.

Si quieres cambiar el ciclo (otra fecha final u otra longitud), regenera las listas con `generar_tienda.py` y recalcula la cueva. Este es el código, con `S` = día juliano de inicio y `N` = longitud:

```
mov eax, edi
sub eax, S
add eax, N*20
xor edx, edx
mov ecx, N
div ecx
lea edi, [rdx+S]
jmp 0x3471b90
```

## Activación en GoldHEN

El archivo de activación es `/data/GoldHEN/patches/settings/0x<hash>.txt`, que contiene `1`. El hash se calcula con djb2 en variante XOR (`h = h*33 ^ c`, empezando en 5381, en 64 bits), aplicado a `Title + Name + AppVer + "/data/GoldHEN/patches/xml/CUSA24767.xml" + AppElf`. Para «Offline mode 1.63» y `01.63` sale `0x5ed0e037733b3af7`.

## ps4debug-NG (notas del protocolo)

- Cabecera de cada comando: `<III` con magic `0xFFAABBCC`, comando y longitud. Éxito = `0x80000000`.
- `PROC_LIST` `0xBDAA0001`: entradas de 36 bytes.
- `PROC_READ` `0xBDAA0002` y `PROC_WRITE` `0xBDAA0003`: cuerpo `<IQI`.
- `PROC_MAPS` `0xBDAA0004`: entradas de **58 bytes** (no 64, como dice su documentación).
- Hay dos procesos `eboot.bin`. El de GT7 es el que tiene un segmento de código de unos 74,7 MB.
- **No hagas barridos completos de memoria** (unos 2,3 GB): pueden cerrar el juego.
