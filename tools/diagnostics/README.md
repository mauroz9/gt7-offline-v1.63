# Diagnostic tools

They need GoldHEN with **ps4debug-NG** loaded (it listens on port 744). To load it, with GoldHEN's BinLoader enabled:

```
nc -w 5 PS4_IP 9090 < ps4debug-ng.bin
```

Results are saved to `~/tmp`.

| Script | What it does |
|---|---|
| `gt7patch.py` | Applies, removes or lists patches **live**, checking the original bytes first. |
| `gt7probe.py` | Installs hit counters on functions (`dealer` and `save` groups) and keeps the last JSON path read. |
| `gt7timing.py` | Reads the boot timers (if you add a timing cave to the XML; see TECHNICAL.md). |
| `gt7state.py` / `gt7mode.py` | Read and change the state of the save-data manager (online, loaded, mode). |
| `gt7read.py` / `gt7range.py` | Read one address or dump memory ranges. |
| `gt7symbols.py` | Resolves Adhoc script symbol names in memory. |
| `gt7cars.py` | Dumps the car table (code → `car_label`). |
| `gt7dns.py` | A DNS server that forwards queries and logs them with timestamps, to see which servers the PS4 contacts. |
| `gt7mem.py` | Base utilities: process list and memory map. |
