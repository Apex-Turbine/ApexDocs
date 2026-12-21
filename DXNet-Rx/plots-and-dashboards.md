# Plots & Multi-Page Dashboards

**DXNet-Rx** renders up to **16 live hardware-accelerated plots per dashboard page** across multiple named pages, adapting automatically to phone, tablet, and desktop screens.

---

## 1. All 9 Plot & Widget Types

![DXNet-Rx Live Plots, FFT Spectra, Gauges, and LED Widgets](images/dxnetrx-page.png)

| Representation | Best For | Key Capabilities |
| :--- | :--- | :--- |
| **`Strip Chart (Full / Decimated)`** | Session trends & transients | Defaults to **full / infinite session duration** with 4,096-point min/max envelope decimation so peaks are never lost; optional rolling time windows (`30s`, `300s`, custom) |
| **`Scope (Single Message)`** | Waveforms, orbits & sweeps | Displays **one incoming message at a time** across time (`s`, `ms`), angle (`deg`, `rad`), or `(x, y)` coordinate domains with automatic X-axis unit labeling |
| **`Spectral / FFT`** | Frequency & vibration analysis | Displays streamed **`SERVER FFT`** or **`ON-DEVICE FFT`** (Hann window, `256–4096` pts) in **Magnitude**, **PSD**, or **dB**, with automatic **Peak (`PK`)** callout and dashed **Peak Hold** |
| **`Session History (Decimated)`** | Full-run overview | Dedicated session-long 4,096-point min/max envelope history chart |
| **`Digital Readout`** | Crisp numeric monitoring | Large monospace readout with units, `OK`/`WARN`/`ALERT` pill, normalized limit track, and `MIN / RMS / MAX` summary *(reports vector max on vector streams)* |
| **`Speedometer Dial`** | RPM, speed, amplitude | `270°` radial gauge with colored Warn/Alert arc bands, live needle, and center readout *(reports vector max on vector streams)* |
| **`Thermometer Gauge`** | Temperatures & thermal margins | Vertical bulb thermometer with limit threshold tick marks and `Max`/`Min` indicators |
| **`Bar Meter`** | Levels, pressures & arrays | Responsive vertical or horizontal bar gauge with limit markers and RMS display |
| **`LED Bar / Status Lamp`** | Alarms & boolean states | 16-segment color-zoned LED meter or glowing Status Lamp (`GOOD` / `WARN` / `ALERT` / `ACTIVE` / `CLEAR`) |

---

## 2. Interactive Controls & Tile Configuration

### On-Plot Gestures & Header Buttons
- **Crosshair Inspection**: Press and drag horizontally on any Cartesian plot (`Strip`, `Scope`, `History`, `FFT`) to inspect exact `(X, Y)` coordinates.
- **Double-Tap Reset**: Double-tap a plot canvas to dismiss the crosshair and reset Spectral Peak Hold and session Min/Max statistics.
- **Maximize (`⛶`)**: Expand a tile to full workspace size; click again to restore the grid.
- **Configure Tile (`⚙`)**: Open the tile settings sheet (only options relevant to the selected plot type are displayed).
- **Remove Tile (`×`)**: Delete the tile and unsubscribe its stream if no other plot references it.

### Tile Configuration Options (`⚙`)
- **Title & Plot Representation**: Rename the tile or change its visualization type on the fly.
- **Channel Data Source Variant & Data Stream**: Switch between Raw/Scaled/Server-FFT variants or browse to a different stream (unused streams are unsubscribed automatically).
- **Strip Chart / History Options**: Toggle **Limit Strip Window** (`Infinite`, `30s`, `300s`, or custom seconds) and adjust **Point Limit (Decimation)** (`256–32768`, default `4096`).
- **Spectral / FFT Options**: Set **FFT Size** (`256–4096` for local FFT), **Spectral Units** (`Magnitude`, `PSD`, `dB`), and **Peak Hold**.
- **LED Options**: Toggle between **`16-Segment LED Bar`** and **`Status Lamp`**.
- **Scaling, Limits & Formatting**: Auto-Scale Y, Warn/Alert band overlays, custom Min/Max range, decimal precision (`0–5`), grid column/row span (`1–4`), and trace accent color.

---

## 3. Multi-Page Dashboards, Pause/Resume & Clear

- **Pages**: Click **`+ Page`** in the top bar to add a new dashboard page, use the dedicated **Rename Active Page** (pencil) button pinned next to **`+ Page`** (or the edit icon on any page tab) to rename it, or **`×`** to delete a page (at least one page always remains). On phones and narrow windows, the Page Tabs bar wraps cleanly onto a second header row.
- **Layout Presets** *(tablet/desktop)*: Switch instantaneously between `Auto Fit`, `1×1`, `2×1`, `2×2`, `3×2`, `3×3`, `4×3`, `4×4 (16)`, `Focus 1+3`, and `Mixed 2+4`.
- **Persistent Background Subscriptions**: Switching tabs never disconnects or drops data—inactive pages continue updating their background Strip histories, Scope frames, and Min/Max statistics while pausing UI redraws until selected again.
- **Pause / Resume**: Freezes all live plot redraws for careful inspection while data continues arriving in background buffers.
- **Clear**: Click **`Clear`** in the top bar (next to Pause/Resume) to remove all plots on the **current page only**, releasing unused subscriptions and saving the workspace while preserving tiles on other pages.
