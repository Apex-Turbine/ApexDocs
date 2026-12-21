# DXNet Control Quick Start Guide

Start operating **APEX DX+** acquisition systems from Windows or Android in under five minutes—using either the built-in **Demo Test Cell** or live DX+ hosts on your LAN.

---

## 1. Install DXNet Control (Free Companion App)

**DXNet Control** is free to download and requires **no separate client license** on the controlling device:

- **Windows 10 / 11 (`x64`)**: Install **DXNet Control** from the **Microsoft Store** (or extract the portable Windows ZIP package on offline test-cell PCs).
- **Android (7.0 / API 24+)**: Install **DXNet Control** from **Google Play** on your Android phone or tablet.

---

## 2. Option A — Test Offline with the Built-In Demo Test Cell

1. Launch **DXNet Control**.
2. Click **`Demo`** in the top-right bar (or **`Launch Demo Test Cell`** on the welcome card).
3. DXNet Control spins up two simulated DX+ DAQ controllers and a live DXNet telemetry publisher so you can test every control, event, telemetry, and audit-log workflow without hardware.

![DXNet Control Demo Test Cell Ready State](images/dxnetcontrol-control.png)

---

## 3. Option B — Connect to Live DX+ Hosts on Your LAN

1. On your DX+ desktop host (`DX+DAQ` or `DX+OnlineAnalysis`), enable **Remote Control Access** in the application toolbar/settings.
2. In **DXNet Control**, click **`+ Connect System`** in the top bar (or open the **`☰`** slide-over menu drawer on phones).
3. Click **`Scan Control`** to discover available DX+ control endpoints on your LAN, or enter a single **`host:port`** (e.g., `192.168.1.50:27100`) and optional **`Alias`** manually, then click **`Connect`**.
4. Verify your **Operator Username** and **Controller Host Label**, then click **`Request Control`** beside the discovered host (or click a **Saved Control Profiles** chip).
5. **Approve on the DX+ Host**: Accept the remote control confirmation dialog displayed on the DX+ desktop. Once approved, the instance card displays an **Approved** badge and live system state.

---

## 4. Operate Acquisition, Recording & Events

1. Check the target checkbox on each DX+ system card you wish to control together (or click **`All`** / **`None`** in the dock, or **`Select All`** / **`Clear`** above the card grid).
2. Use the **Persistent DAQ Control Dock** at the top of the window:
    - Click **Start** to begin live acquisition across all targeted hosts.
    - Click **Record** *(available when continuous database writers are configured)* or **Event** to begin recording data.
    - Adjust the **4-digit Event #** spinner and **Flag** (`A` Accel, `D` Decel, `T` Transient, `S` Steady State, or custom/comma-separated flags), or click **Next** to increment and mark the next test-cell event.
    - Click **Stop** to halt acquisition cleanly.

![DXNet Control Active Event Recording](images/dxnetcontrol-recording.png)

---

## 5. Monitor Live Scalar Telemetry & Review the Audit Log

1. Switch to the **`Data`** tab (or click a **Linked DXNet Transmitter** button at the bottom of a system card).
2. Click **`+ Pick Channels`** to add live `Digital Readout`, `Speedometer`, `Thermometer`, `Bar Gauge`, or `LED` cards.
3. Click **`Reset Min/Max`** to clear session extrema, **`Pause`** to freeze redraws, or **`Clear`** to remove all active data plots in one click.
4. Switch to the **`Log`** tab to search, filter, inspect **`TIMED SESSION / RECORDING / EVENT RUNS`**, load older entries, and export your timestamped session history as **CSV** or a **Text Report** (saved locally and copied to your clipboard).

---

## Next Steps

- Deep dive into fleet targeting and event metadata in **[Fleet Control, Recording & Events](fleet-control-and-events.md)**.
- Configure scalar widgets, custom limits, audit exports, and LAN ports in **[Live Telemetry & Operator Audit Log](telemetry-and-audit-log.md)**.
