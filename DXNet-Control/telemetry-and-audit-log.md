# Live Telemetry & Operator Audit Log

---

## 1. Live Scalar Telemetry Displays (`Data` Tab)

The **`Data`** tab lets operators monitor critical time-domain measurements while keeping the **Persistent DAQ Control Dock** accessible at the top of the screen.

![DXNet Control Data Tab — Live Scalar Telemetry Widgets](images/dxnetcontrol-data.png)

### Connecting Telemetry Streams
- Click **`+ Connect Data`** to scan the LAN for `_dxnet._tcp.local` transmitters or connect manually by Host/IP and Control Port (default `27126`), **or**
- Click a **Linked DXNet Transmitter** shortcut on any connected DX+ system card in the **`Control`** tab.

Active telemetry connections appear as compact status chips below the toolbar showing live state and a one-click disconnect (`×`) button.

### Picking Channels & Variants (`+ Pick Channels`)
- Browse origin-collapsed time-domain channels and choose **Raw** or **EU Scaled** variants.
- For high-rate vector waveforms, DXNet Control automatically computes and displays the **per-frame maximum** amplitude alongside session `Min`, `Max`, and `RMS`.

### 5 Hardware-Accelerated Scalar Widgets
1. **Digital Readout** (`TextDigital`): Large monospace value, engineering units, limit status pill, normalized range track, and `MIN / RMS / MAX`.
2. **Speedometer Dial** (`Speedometer`): `270°` radial gauge with colored Warn/Alert arc bands and live needle.
3. **Thermometer Gauge** (`Thermometer`): Vertical bulb thermometer with threshold tick marks.
4. **Bar Gauge** (`BarGauge`): Horizontal or vertical bar meter with limit markers.
5. **LED Widget** (`LedWidget`): 16-segment color-zoned LED bar or glowing Status Lamp.

### Widget & Toolbar Actions
- **Configure (`⚙`)**: Change widget title, display type, decimal precision, accent color, custom min/max range, and custom Warn/Alert limit overrides.
- **Remove (`×`)**: Delete an individual widget and release its stream subscription if unused by other widgets.
- **Double-Tap / `Reset Min/Max`**: Double-tap any widget canvas to reset its session Min/Max, or click **`Reset Min/Max`** in the toolbar to reset all widgets at once.
- **`Clear`**: Removes **all** currently added data plots in one click, immediately releasing all telemetry stream leases and saving the workspace.
- **`Pause` / `Resume`**: Pauses canvas redraws for inspection while background stream ingestion continues.

---

## 2. Operator Audit & Event Log (`Log` Tab)

DXNet Control records a timestamped audit trail of every remote control action, approval outcome, state transition, event transition, and error:

![DXNet Control Log Tab — Operator Audit and Event Log](images/dxnetcontrol-log.png)

- **Category Filter Pills**: Narrow entries to `All`, `System`, `Recording`, `Event`, `Connection`, `Approval`, `StateChange`, or `Error`.
- **Live Search & `Errors Only`**: Filter by action name, instance name, or operator notes, or toggle **`Errors Only`** to isolate faults.
- **Export & Maintenance**:
    - **`Export CSV`**: Exports filtered or complete audit entries as a spreadsheet-ready `.csv` file.
    - **`Export Report`**: Exports a human-readable plain-text session report.
    - **`Clear`**: Clears stored audit log entries.

---

## 3. Themes, Persistence & Network Ports

- **Themes**: Cycle between **`DX+ Dark`** *(default)*, **`Midnight OLED`**, **`Slate`**, **`DX+ Blue`**, and **`Engineer Light`** using the top-right theme button.
- **Automatic Persistence**: Theme, operator username, controller hostname, default event metadata, saved endpoint lists, and configured telemetry widgets save automatically (`dxnet-control-workspace.json`). **Passwords are never stored on disk**, and Android cloud auto-backup is disabled (`android:allowBackup="false"`). See the **[Privacy Policy](../Release%20Policies/privacy-policy.md)** for full details.
- **Required Network Ports**:

| Service | Protocol / Port | Purpose |
| :--- | :--- | :--- |
| **mDNS Discovery** | UDP `5353` multicast `224.0.0.251` | Auto-discovery of `_dxcontrol._tcp.local` and `_dxnet._tcp.local` |
| **DX+ Remote Control** | TCP `27100+` | DXNet Remote Manager control commands & state polling |
| **DXNet Telemetry Control** | TCP `27126` *(default)* | Stream catalog & `PUB_INFO` discovery |
| **DXNet Telemetry Streaming** | TCP `27126–27176` | DXNet Transmit live channel telemetry |
