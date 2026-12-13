# GT7 1.63 Offline (PS4 · GoldHEN)

*[Leer en español](README.es.md)*

A patch to play **Gran Turismo 7 version 1.63 (CUSA24767, Europe)** without a connection to the game servers, on a PS4 running **GoldHEN**, using GoldHEN's built-in *Game Patch*.

**Tested on:** PS4 firmware **13.52** · GoldHEN **2.4b18.x** · GT7 **1.63** (CUSA24767, EU).

> This project is for playing **your own copy** when the servers are unavailable. It ships no game files, does not unlock paid content (DLC) and does not work for online play.

## What works ✅

| Feature | Status |
|---|---|
| Boots without waiting for sign-in | ✅ |
| **Fast boot** (from ~73 s down to ~13 s), with no changes to the PS4's network settings | ✅ |
| **Local saving and loading** (using the game's original save system) | ✅ |
| Campaign: Cafe, World Circuits and credit payouts | ✅ |
| **Used car dealer**: lists per Cafe menu (menus 0–9) | ✅ |
| **Automatic, perpetual daily rotation** (used cars and Legend Cars, real data on a 208-week cycle) | ✅ |
| Buying cars | ✅ |
| Nickname (offline user profile) | ❌ skip it with "Close" |
| **Legend Cars** and **Brand Central** | 🟡 ready, untested (they unlock later in the campaign) |

See the full list in [docs/STATUS.md](docs/STATUS.md).

## Quick install

1. Copy `patches/CUSA24767.xml` to `/data/GoldHEN/patches/xml/` on the PS4.
2. Enable the "Offline mode 1.63" patch in GoldHEN.
3. Upload the dealership lists (`data/dealer_lists.zip`) to the game's data folder.

Step by step, with every command: **[docs/INSTALL.md](docs/INSTALL.md)**.

## Layout

```
patches/CUSA24767.xml          GoldHEN patch (40 lines, version 01.63)
data/dealer_lists.zip          2,927 dealership lists (1,456-day cycle + Cafe menus)
data/car_codes.csv             car code -> internal name (car_label) table for 1.63
tools/dealers/                 build and upload the dealership lists
tools/diagnostics/             live reverse-engineering tools (ps4debug): probes, patches, memory reads
docs/                          install guide, technical details, status, comparison with 1.71
```

## How it was made

All the technical work (addresses, what each patch line does and how it was found) is in **[docs/TECHNICAL.md](docs/TECHNICAL.md)**, so anyone can pick it up.

## Credits

- **The community 1.71 offline patch** ([jimnastic89/gt7patcher](https://github.com/jimnastic89/gt7patcher)): used as a reference for which features need patching. See [docs/COMPARISON_1.71.md](docs/COMPARISON_1.71.md).
- **[GT7 Info](https://github.com/ddm999/gt7info)** (ddm999, MIT-0 license): real data for used cars, Legend Cars, Brand Central and Cafe menus.
- **[GoldHEN](https://github.com/GoldHEN/GoldHEN)** (SiSTR0) and its Game Patch.
- **[ps4debug-NG](https://github.com/Pharaoh2k/ps4debug-NG)** (Pharaoh2k): live memory reads and writes.
- **[GTAdhocToolchain](https://github.com/Nenkai/GTAdhocToolchain)** (Nenkai): the Adhoc instruction table used to read the game scripts in memory.

## Contributing

Contributions go through **Pull Requests**; nobody else can push to the repository. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code and documentation under the MIT license ([LICENSE](LICENSE)). Gran Turismo is a trademark of Sony Interactive Entertainment / Polyphony Digital; this project is not affiliated with them.
