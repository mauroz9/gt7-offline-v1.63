# Goals and status

## Done ✅

- [x] The game no longer waits for sign-in (`MLoginUser::isOnline`).
- [x] Local saving and loading (the *BatchQueue* manager in mode 4, "local data").
- [x] Fast boot: from ~73 s to ~13 s, by cutting the PSN and network waits inside the game.
- [x] Used car dealer with local lists (`/APP_DATA`).
- [x] Lists per Cafe menu (menus 0–9, `CC_10`…`CC_19`), with real data.
- [x] **Automatic, perpetual** daily rotation of used cars and Legend Cars (1,456-day cycle with real data).
- [x] Buying cars.
- [x] World Circuits: races and credit payouts.

## To test 🟡

- [ ] **Legend Cars**: data ready in `shop_info_YYYYMMDD.json`; it unlocks later in the campaign.
- [ ] **Brand Central**: full 297-car catalogue ready; it unlocks later.
- [ ] Switch from the fixed lists to the daily rotation when reaching **menu 10** (`CC_20`).
- [ ] Check that the list number follows the `CC_<10 + menu>` rule for every menu (confirmed on menu 1).

## To do ❌ (the community 1.71 patch covers these, see COMPARISON_1.71.md)

- [ ] **"Limited stock"** and **"sold out"** notices (`soldout_info`: `status` + `car_label`; the `status` values are still unknown). For now, sold-out cars are simply left out.
- [ ] **Scapes and photos**: saving photos and thumbnails.
- [ ] **GT Auto**: saving liveries, decals and styles.
- [ ] **Offline profile**.
- [ ] Daily distance challenge (**workout**).
- [ ] Gifts, roulette tickets and brand invitations.
- [ ] **Nickname** (new save and World Circuits): the field does not open the keyboard. Cause found: `NameEntryRootEvent` uses `VegasUserControl`, which asks the server for the user profile and fails with `CE-210717` (`0x804101e6`, host not found). Fixing it needs an offline user profile (the 1.71 patch has one). For now, press **Close** to skip it.
- [ ] A "test sarah" debug message that shows up at some point in the campaign.
