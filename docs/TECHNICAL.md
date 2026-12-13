# Technical details

All addresses are from `eboot.bin` **01.63 (CUSA24767)** with base **0x400000**, the same convention GoldHEN's Game Patch uses. At runtime the game loads at 0x400000 without ASLR, so they match the in-memory addresses.

## How the work was done

1. **Static analysis** of the decrypted `eboot.bin`: strings, RIP-relative `lea` references, SCE relocations (`DT_SCE_RELA`) and Polyphony's reflection tables. The methods exposed to scripts (class, method, thunk and implementation) are in `docs/analysis/methods_1.63.tsv`.
2. **The game's own log**: `/mnt/sandbox/CUSA24767_000/download0/APP_DATA/logs/archived.log`. It shows the Adhoc scripts (`gt7/...ad`, `.swift`) with their line numbers.
3. **Scripts in memory**: the game loads scripts as objects (one per instruction) carrying their line and opcode (`opcode | line << 8`). The opcodes are GTAdhocToolchain's (`InstructionBase.cs`) and symbols are `std::string` at `object + 8`. That is how `CheckLoginStatus` (`PlayerStatusControl.swift`, lines 1057–1071) was read.
4. **ps4debug-NG** (port 744) to read and write memory live:
   - **Probes**: counters at function entry. See `tools/diagnostics/gt7probe.py`.
   - **Live patches**: `gt7patch.py`.
   - **Timers** with `rdtsc` around imports: `gt7timing.py`.
5. **Imports**: NIDs are computed as `base64(SHA1(name + 518D64A635DED8C1E6B039B1C3E55230)[:8])`. They are looked up in `DT_SCE_SYMTAB` / `DT_SCE_JMPREL`, and the PLT stubs (`ff 25 rel32`) are located through their GOT slot.

Free gaps used for new code and data:

- **Code:** from the end of the text segment to the end of its page, `0x4eaabf8` to `0x4eac000`.
- **Data:** from the end of `.bss` to the end of its page, `0x6babdd0` to `0x6bac000`.

## 1. Session and local mode

| Address | Change | Why |
|---|---|---|
| `0x38667f0` | `xor eax,eax; ret` | `MBatchManagerBehavior::IsOffline` → false (scripts). |
| `0x3866870` | `mov al,1; ret` | `IsUseLocalData` → true. |
| `0x3866890` | `xor eax,eax; ret` | `IsUseServerData` → false. |
| `0x3866950` | `mov al,1; ret` | `MBatchManagerBehavior::IsOnline` → true. |
| `0x3b96430` | `mov al,1; ret` | `PlayerStatus::MSystemBehavior::IsOnline` → true: removes the "offline mode" warning. |
| `0x2f771d0` | `mov al,1; ret` | **`MLoginUser::isOnline`**. This is what `CheckLoginStatus` checks (`userOnline = Bool(Player.login_util.isOnline())`). Without it the game calls `makeSureLogin` and keeps retrying, and the dealer never loads. |

## 2. Local saving (the *BatchQueue* manager)

Manager object: pointer at `0x6b828a8`. Fields: `+0x11` online, `+0x12` save loaded, `+0x13` stop, `+0x14` mode (0 or -1 offline, 4 local data, 5 or more server), `+0x18` restart request.

How it works: changes to the save are recorded with `EnterBatch`/`LeaveBatch`. The record is created at `0x1a572d0`, pushed to the queue at `0x1a573b0`, applied by the manager thread (`0x1a5be70`) and written to disk (`0x1a6b090` → `0x1a69fb0`). All of that required "online with mode > 0".

| Address | Change | Why |
|---|---|---|
| `0x1a5d4b6` | `ffffffff` → `04000000` | In the offline branch of init, the mode becomes 4 instead of -1. |
| `0x1a5ef49` | `jne` → `jmp` | The manager thread stays alive even if init reports "offline". |
| `0x1a572e6` | `74 06` → `90 90` | Create the change record without requiring "online". |
| `0x1a576d9` | `74 73` → `90 90` | Same, in the twin function. |
| `0x1a573c3` | `74 46` → `90 90` | Push the record to the queue without requiring "online". |
| `0x1a5efc4` | `je` → `jmp` | The thread loop ignores the restart request (`+0x18`). |
| `0x1a57990` | `ret` | Disables "restart the save system". It fires, for example, on `BatchQueue::pop() sequence does not increment by one` while loading a save, and used to stop the thread with mode 0. |

Loading: `ReadSaveData` (`0x1a688e0`) returns -1 if the block is empty, 0 if it fails but carries on, 1 for a new save and 2 when loading succeeded. The offline init branch (`BatchQueue::init offline LoadSaveData`) already loads the local save.

## 3. Fast boot

Cause: with a DNS that blocks PSN by answering `0.0.0.0`, the system keeps trying to connect, and the game **waited for the PSN state to settle** by polling `sceNpGetState`. This was confirmed with a DNS that fails instantly (13 s boot) and with timers on 16 PSN functions (only `sceNpTrophyRegisterContext` takes time, about 3.3 s, which is normal).

| Stub | Function | Change |
|---|---|---|
| `0x3d471d0` | `sceNpGetState` | **`*state = 1` (signed out); `return 0`**. This is the key change. |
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

Without `sceNpGetState`, the other changes only brought boot down to about 39 s. They are kept because they avoid needless traffic and waits.

## 4. Dealerships

The shop request (`0x3c241c0`) takes `(shop, callback, local, name)`. Shops are 0 used cars, 1 Legend Cars, 2 Brand Central and 0x10 `shop_info`. With `local=1` the game downloads nothing: it reads a local JSON by path (`pjson ReadFile`, `0xf9d4a0`).

| Address | Change | Why |
|---|---|---|
| `0x395b1e7` | `call 0x38e4690` → `xor eax,eax` | Single used-car request: always local. |
| `0x3953e29` | same | Multi request (`GetCarItemListsAsync`, the one the screen uses). |
| `0x395b0bd` | `xor r13d,r13d` → `mov r13b,1` | Single Legend Cars and Brand Central requests: local. |
| `0x3954573` | `xor edx,edx` → `mov dl,1` | `shop_info`: local. |
| `0x4692290` | `carshop/%s/19700101.json` → `/APP_DATA/%s_19700101.json` | Generic list. |
| `0x46922b0` | `carshop/%s/%s.json` → `/APP_DATA/%s_%s.json` | Named lists: `BeforeMB601`, `CC_<n>`. |
| `0x46922d0` | `%s/%4d%02d%02d.json` → `/APP_DATA/%s_%4d%02d%02d.json` | Dated lists. |

How the game picks a list (`0x395af60` / `0x3953e00`):

- `0x38e4690` false → if `0x38e9480` is true, it uses `BeforeMB601`;
- otherwise, if `0x38e9270` is true, it uses `CC_<n>`;
- otherwise, it uses the generic one.

Confirmed: **Cafe menu 1 = `CC_11`**, so the rule is `CC_<10 + menu>`.

When it processes `shop_info`, the game reads the `used_car_dealer`, `legend_car_dealer` and `brand_central_dealer` sections, and **all of them must exist**. If one is missing, it tries to read the car list of an empty object (null pointer access) and the game crashes. Also, `shop_info` is only requested if the used-car list was read successfully.

### List format

```json
{"online_car_shop": {"cars": [
  {"id": 1, "is_new": false, "is_hot": false, "is_pick": false, "fluctuations": 0,
   "price": 13000, "rarity": 0, "discount_price": 0,
   "car_parameter": {"car_label": "fit_hybrid_14", "basic_info": {"variation": 0}}}
]}}
```

- `car_parameter` is parsed by `0x25a2930`, which requires `car_label` (it must exist in the car table) and `basic_info` (an object). If one car is invalid, **the whole list is discarded**.
- Optional fields seen in the reader: `generic_banner`, `special_banner`, `discount`, `brands`, `car_delivery_stage`, `soldout_info` (`{"status": n, "car_label": "..."}`), `fluctuations`, `rarity`.
- Code → `car_label` table: in memory, the vector pointer is at `0x61ac598`, with 0x208-byte entries (code at `+0`, name pointer at `+8`). The extracted table is `data/car_codes.csv`.

## 5. Perpetual daily rotation

- **Cave `0x4eab000`**, called from `0x3c24616` in the path builder `0x3c245f0`. If the local list has no name or is `CC_20` or higher (menu 10 onwards), it uses the **dated** path instead of the named one. So from menu 10 on, used cars rotate daily as in the original game.
- **Cave `0x4eab060`**, called from `0x3c2464d`. The game computes the **Julian Day Number** (days since 4713 BC; hence the 12 h added first) and passes it to `0x3471b90`, which turns it into a date. The cave maps it to a day inside a **1,456-day (208-week)** cycle starting at Julian day **2459930 (2022-12-16)**:
  `day = S + ((day - S + 1456*20) mod 1456)`.
  The cycle's dates, 2022-12-16 to 2026-12-10, carry **real** GT7 Info rotations. The cycle repeats forever and keeps the day of the week.

To change the cycle (another end date or length), regenerate the lists with `build_dealer_lists.py` and rebuild the cave. This is the code, with `S` = start Julian day and `N` = length:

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

## Enabling in GoldHEN

The settings file is `/data/GoldHEN/patches/settings/0x<hash>.txt`, containing `1`. The hash is XOR-variant djb2 (`h = h*33 ^ c`, starting at 5381, 64-bit) over `Title + Name + AppVer + "/data/GoldHEN/patches/xml/CUSA24767.xml" + AppElf`. For "Offline mode 1.63" and `01.63` it is `0x5ed0e037733b3af7`.

## ps4debug-NG (protocol notes)

- Command header: `<III` with magic `0xFFAABBCC`, command and length. Success = `0x80000000`.
- `PROC_LIST` `0xBDAA0001`: 36-byte entries.
- `PROC_READ` `0xBDAA0002` and `PROC_WRITE` `0xBDAA0003`: body `<IQI`.
- `PROC_MAPS` `0xBDAA0004`: **58-byte** entries (not 64 as its documentation says).
- There are two `eboot.bin` processes. GT7's is the one with a code segment of about 74.7 MB.
- **Do not do full memory scans** (about 2.3 GB): they can crash the game.

## Under investigation: nickname (offline user profile)

`gt7/menu/app/profile_setting/events/NameEntryRootEvent.swift`, `onInitialize` (read from memory):

- L17–18: sets up the screen; L33 sets the text field to **disabled**.
- L21: `RequestUserGetUserProfile()` → on success (L24–28) fills the field with the current nickname.
- L36: `RequestUserGetExtendedUserInfo()` → on success (L39–56) shows `OPT_NICKNAME_CHANGE_REMAIN_COUNT` with `nickNameChangesLeft`, and **enables the field** only if changes are left (L41–42). The Next and Close buttons are also set up here.
- Saving goes through `RequestUserUpdateUserProfile` (`vegas::user::UpdateUserProfileRequest.setNickName`).

All three are native methods of `GTGameSystem::Vegas::MVegasBehavior`:

| Method | Implementation |
|---|---|
| `RequestUserGetUserProfile` | `0x385d110` |
| `RequestUserGetExtendedUserInfo` | `0x3859e70` |
| `RequestUserUpdateUserProfile` | `0x3860c50` |

Offline, both requests fail (`CE-210717`, `0x804101e6`), so the field never gets enabled. A fix needs these three requests answered locally (a small offline profile stored in `/APP_DATA`), similar to what the 1.71 patch does with `offline_profile_%08x.bin`.
