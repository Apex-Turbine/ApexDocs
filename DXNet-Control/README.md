# DXNet Control — Remote DAQ Control & Telemetry Monitor

**DXNet Control** is a cross-platform remote fleet control, event recording, live scalar telemetry monitoring, and operator audit logging application for **Windows** and **Android**. It enables test-cell engineers and operators to discover and control one or more **APEX DX+** (`DX+DAQ`, `DX+OnlineAnalysis`) systems over the LAN, manage continuous and event-driven recording with rich test-cell metadata, monitor live scalar/vector-max channels over **DXNet**, and export timestamped operator audit trails.

> [!TIP]
> New to DXNet Control? Follow the **[DXNet Control Quick Start Guide](quick-start.md)** to test offline with the built-in Demo Test Cell or connect to a live DX+ acquisition system.

---

## System Overview

```mermaid
flowchart LR
    subgraph Hosts["APEX DX+ Acquisition & Analysis Hosts"]
        CTRL["Remote Control Server<br/>(:27100+)"]
        DXNET["DXNet Telemetry Publisher<br/>(:27126+)"]
        APPROVE["Host Operator Approval Prompt"]
    end

    subgraph App["DXNet Control (Windows & Android)"]
        DOCK["Persistent DAQ Control Dock<br/>(Start / Record / Event / Next / Flags)"]
        FLEET["Control Tab<br/>(Multi-System Fleet Cards & Health)"]
        DATA["Data Tab<br/>(5 Live Scalar Widgets + Clear)"]
        LOG["Log Tab<br/>(Filterable Audit Trail & CSV/Report Export)"]
    end

    APPROVE --> CTRL
    CTRL <-->|"DXNet Remote Manager Control & State"| FLEET
    CTRL <-->|"Fleet Commands"| DOCK
    DXNET -->|"DXNet Telemetry Streaming"| DATA
    FLEET --> LOG
    DOCK --> LOG
```

![DXNet Control Fleet Dashboard and Persistent DAQ Dock](images/dxnetcontrol-control.png)

---

## Key Capabilities

- **Windows & Android Distribution (Free Companion App)**: Available **free** via **Microsoft Store** (`APEXTesting.DXNet-Ctrl`) and **Google Play** (`com.apextesting.dxnetcontrol`), plus portable Windows ZIP packages for offline test-cell workstations. No separate client license is required on the controlling device—connect directly to licensed **APEX DX+** systems on your LAN or test offline using the built-in **Demo Test Cell**.
- **Operator-Approved Remote Control**: Discovers DX+ hosts automatically on your LAN (or connects via **`host:port`** and saved profiles), triggers a desktop approval prompt on the DX+ host showing the remote operator's username and device, and automatically releases control on disconnect.
- **Persistent DAQ Control Dock**: Always-visible top bar across **`Control`**, **`Data`**, and **`Log`** tabs with deterministic state-gated **Start/Stop**, **Record/Stop**, **Event/Next**, 4-digit **Event #** spinner, quick **Event Flags** (`A` Accel, `D` Decel, `T` Transient, `S` Steady State, plus custom/comma-separated flags), a recessed overall status and live clock/timers strip, inline Quick Metadata fields (`Quick event note`, `Test Cell / Rig`, `Test ID`, **`Metadata...`**), quick flag chips, and **`All`** / **`None`** target buttons.
- **Multi-System Fleet Dashboard**: Target all or selected systems simultaneously, monitor per-host event numbers, live write rates (`MB/s`), available storage bars, component statuses, review the compact **`RECENT LOG`** strip at the bottom of the **`Control`** tab, and jump directly into linked DXNet telemetry streams.
- **Live Scalar Telemetry Displays (`Data` Tab)**: Monitor time-domain Raw or EU Scaled channels (and per-frame maxima of dynamic vector channels) using 5 hardware-accelerated widgets (`Digital Readout`, `Speedometer Dial`, `Thermometer Gauge`, `Bar Gauge`, `LED Widget`) with orientation and LED style options, 4-level custom alert thresholds, **`Add & Pick Another`**, `Reset Min/Max`, **Clear** (remove all plots), and Pause/Resume.
- **Operator Audit & Event Log (`Log` Tab)**: Automatically records every command, approval, state change, event marker, and error with category filters, search, `Errors Only`, **`Show Older Entries`** pagination, a **`TIMED SESSION / RECORDING / EVENT RUNS`** footer card, and **CSV / Text Report** export (saved locally and copied to clipboard).
- **Responsive Mobile Drawer**: On phones and narrow windows, a slide-over menu drawer (`☰`) provides quick access to connections, Demo Mode, theme switching, and Event Metadata.

---

## Documentation Guides

| Guide | Topics Covered |
| :--- | :--- |
| **[Quick Start Guide](quick-start.md)** | Installing DXNet Control, launching the offline Demo Test Cell, connecting to a live DX+ host with approval, running acquisition/events, and adding telemetry widgets |
| **[Fleet Control, Recording & Events](fleet-control-and-events.md)** | LAN auto-discovery, manual **`host:port`** & Saved Control Profiles, host approval, fleet targeting, Persistent DAQ Dock (status/clock strip & inline Quick Metadata), Continuous vs Event-Only modes, **`RECENT LOG`** strip, and component health |
| **[Live Telemetry & Operator Audit Log](telemetry-and-audit-log.md)** | Connecting telemetry streams & Saved Data Stream Profiles, channel picking (`Add & Pick Another`), all 5 scalar widgets (orientation, LED style, 4-level custom alerts), `Reset Min/Max` & `Clear`, Audit Log pagination, timed runs, clipboard exports, themes, and network ports |
| **[Privacy Policy](../Release%20Policies/privacy-policy.md)** | Local-only LAN control & telemetry, zero cloud tracking, local audit log & workspace storage, Android/Windows permissions, and data deletion |
