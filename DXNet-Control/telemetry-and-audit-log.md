# Live Telemetry & Operator Audit Log

---

## 1. Live Scalar Telemetry Displays (`Data` Tab)

The **`Data`** tab lets operators monitor critical time-domain measurements while keeping the **Persistent DAQ Control Dock** accessible at the top of the screen.

![DXNet Control Data Tab — Live Scalar Telemetry Widgets](images/dxnetcontrol-data.png)

### Connecting Telemetry Streams
- Click **`+ Connect Data`** (or **`+ Connect Data Stream`** in the empty state / **`☰`** mobile drawer) and click **`Scan Data Streams`** to discover **DXNet** telemetry publishers on your LAN,
- Enter a single **`host:port`** (e.g., `192.168.1.50:27126`) and optional **`Alias`** manually and click **`Connect`**,
- Tap any chip under **Saved Data Stream Profiles** to reconnect quickly, **or**
- Click a **Linked DXNet Transmitter** shortcut on any connected DX+ system card in the **`Control`** tab.

Active telemetry connections appear as compact status chips below the toolbar showing live state and a one-click disconnect (`×`) button.

### Picking Channels & Variants (`+ Pick Channels`)
- Browse origin-collapsed time-domain channels and choose **Raw** or **EU Scaled** variants.
- For high-rate vector waveforms, DXNet Control automatically computes and displays the **per-frame maximum** amplitude alongside session `Min`, `Max`, and `RMS`.
- Click **`Add & Pick Another`** to add the configured widget and immediately remain in the picker to add additional channels, or **`Save Widget`** to finish.

### 5 Hardware-Accelerated Scalar Widgets
1. **Digital Readout**: Large monospace value, engineering units, limit status pill, normalized range track, and `MIN / RMS / MAX`.
2. **Speedometer Dial**: `270°` radial gauge with colored Warn/Alert arc bands and live needle.
3. **Thermometer Gauge**: Vertical bulb thermometer with threshold tick marks.
4. **Bar Gauge**: Horizontal or vertical bar meter with limit markers.
5. **LED Widget**: 16-segment color-zoned LED bar or glowing Status Lamp.

### Widget & Toolbar Actions
- **Configure (`⚙`)**: Change widget title, display type, **Gauge Orientation**, **LED Style**, decimal precision, accent trace color, **Show Limit Markers**, **Custom Min/Max** range, and **Custom Alerts** with 4-level thresholds (**Low Alert**, **Low Warn**, **High Warn**, **High Alert**).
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
- **Pagination & Timed Runs**:
    - Click **`Show Older Entries`** at the bottom of the list when additional matching history entries exist.
    - A **`TIMED SESSION / RECORDING / EVENT RUNS`** footer card summarizes completed and active timed acquisition, recording, and event runs.
- **Export & Maintenance**:
    - **`Export CSV`**: Saves filtered/complete audit entries as a spreadsheet-ready `.csv` file in local app data **and** copies the CSV to your system clipboard.
    - **`Export Report`**: Saves a human-readable plain-text session report locally **and** copies it to your system clipboard.
    - **`Clear`**: Clears stored audit log entries.

---

## 3. Mobile Drawer, Themes, Persistence & Network Ports

- **Responsive Mobile Menu (`☰`)**: On phones and narrow screens, tap the hamburger button in the top-left corner to open the slide-over drawer containing **`+ Connect System`**, **`+ Connect Data Stream`**, **`Launch Demo Test Cell`**, **Theme** switcher, and **`Edit Event Metadata & Notes...`**.
- **Themes**: Cycle between **`DX+ Dark`** *(default)*, **`Midnight OLED`**, **`Slate`**, **`DX+ Blue`**, and **`Engineer Light`** using the top-right theme button (or the mobile menu drawer).
- **Automatic Persistence**: Theme, operator username, controller host label, default event metadata, saved endpoint lists, and configured telemetry widgets save automatically (`dxnet-control-workspace.json`). **Passwords are never stored on disk**, and Android cloud auto-backup is disabled. See the **[Privacy Policy](../Release%20Policies/privacy-policy.md)** for full details.
- **Required Network Ports**:

| Service | Protocol / Port | Purpose |
| :--- | :--- | :--- |
| **mDNS Discovery** | UDP `5353` multicast `224.0.0.251` | Auto-discovery of `_dxcontrol._tcp.local` and `_dxnet._tcp.local` |
| **DX+ Remote Control** | TCP `27100+` | DXNet Remote Manager control commands & state polling |
| **DXNet Telemetry Control** | TCP `27126` *(default)* | Stream catalog & transmitter endpoint discovery |
| **DXNet Telemetry Streaming** | TCP `27126–27176` | DXNet Transmit live channel telemetry |
