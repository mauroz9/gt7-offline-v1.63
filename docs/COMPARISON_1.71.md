# Comparison with the 1.71 offline patch

Reference: the **"Offline mode"** group in the version 1.71 XML at
[jimnastic89/gt7patcher](https://github.com/jimnastic89/gt7patcher) (`xmlpatches/CUSA24767.xml`), 589 lines.
That XML has no comments. The features in the table were inferred from the strings its routines contain
(paths, field names and file names).

| Feature | 1.71 (community) | This project (1.63) |
|---|---|---|
| Play without signing in | ✅ | ✅ |
| Saving | ✅ its own save system (`/gt7save…`, `.tmp`, `.bin`, `AutoSave`) | ✅ the game's **original** save system, re-enabled |
| Used cars and Legend Cars | ✅ (`used_car_dealer`, `legend_car_dealer`, `car_parameter`, `_variant`) | ✅ with perpetual daily rotation |
| Brand Central | ✅ catalogue in a file (`/SYSTEM_ROOT/data/gt7offline/shop_catalog_171`) | 🟡 ready in `shop_info` |
| Sold out and limited stock | ✅ (`soldout_info`, `status`) | ❌ |
| Offline profile | ✅ (`/APP_DATA/offline_profile_%08x.bin`) | ❌ |
| Photos and Scapes | ✅ (`%s/offline_photo`, `thumb.png`, `image/png`, `image/jpeg`, `ScapesProject`) | ❌ |
| Liveries and decals | ✅ (`author_`, `modelCode`, `custom_`, `name_`, `#STYLWD1`, `CARCTRY`, `#TNR%d`) | ❌ |
| *Workout* history | ✅ (`workout_history`) | ❌ |
| Fast boot | ? | ✅ (~13 s) |
| DLC unlock | separate groups | ❌ out of scope for this project |

## Different approaches

- The 1.71 patch **replaces** whole systems (saving, profile, photos) with its own implementations that write files on the PS4.
- This project **re-enables the game's original systems**, which already store data locally (the *BatchQueue* save and the dealers' local lists), and feeds JSON files to what used to come from the server. That keeps the patch small (40 lines) and easy to follow.
- Addresses are **not compatible** across versions: every function has to be found again in 1.63.
