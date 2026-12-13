# Installation guide

## Requirements

- A PS4 with **GoldHEN**. Tested on firmware **13.52** with GoldHEN 2.4b18.x.
- **Gran Turismo 7 version 1.63, Europe (CUSA24767)** installed. The patch uses addresses from that exact version (`AppVer="01.63"`) and does not work on any other.
- A computer on the same network as the PS4, with **Python 3** and `curl`.
- On the PS4, **Settings → GoldHEN**:
  - *Server Settings*: **FTP** server enabled (port 2121).
  - *Plugins*: **Enable Plugins Loader** and **Enable Game Patch Plugin** turned on.

In the commands below, replace `PS4_IP` with your console's IP address.

## 1. Upload the patch

```
curl -T patches/CUSA24767.xml ftp://PS4_IP:2121/data/GoldHEN/patches/xml/CUSA24767.xml
```

## 2. Enable the patch

Enable it from GoldHEN's patch menu, or create its settings file directly:

```
echo 1 > enable.txt
curl -T enable.txt ftp://PS4_IP:2121/data/GoldHEN/patches/settings/0x5ed0e037733b3af7.txt
```

`0x5ed0e037733b3af7` is the ID GoldHEN computes for the "Offline mode 1.63" group. If you had any other CUSA24767 patch enabled (for example the 1.71 one), disable it.

## 3. Upload the dealership lists

**Open GT7** and wait until you reach the menu, so the game's data folder exists. Then run:

```
python3 tools/dealers/upload_dealer_lists.py PS4_IP data/dealer_lists.zip
```

That is 2,927 files (about 98 MB) and takes a few minutes. They go to `download0/APP_DATA`, which is persistent storage, so **you only need to do this once**.

## 4. Check

Close GT7 and open it again. GoldHEN should show **"1 Patches Applied, 40 Patch Lines Applied"**. The game should:

- reach the menu in about 13 seconds,
- not show "offline mode",
- keep your progress after closing and reopening,
- show cars at the used car dealer.

## Tips

- **Back up your save** now and then. Over FTP, copy `/user/home/<your_user>/savedata/CUSA24767/`, especially `sdimg_sce_sdmemory` and `sce_sdmemory.bin`.
- The **first** time, the game starts with no save, because it had never managed to write one before. From then on it saves normally.
- You do not need to change the PS4's DNS or network settings: the patch cuts the network waits inside the game itself.

## Uninstall

Delete `/data/GoldHEN/patches/settings/0x5ed0e037733b3af7.txt`, or disable the patch in GoldHEN.
