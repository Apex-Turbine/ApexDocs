# DXNet Control — Remote DAQ Control & Telemetry Monitor

**DXNet Control** is a cross-platform remote fleet control, event recording, live scalar telemetry monitoring, and operator audit logging application for **Windows** and **Android**. It enables test-cell engineers and operators to discover and control one or more **APEX DX+** (`DX+DAQ`, `DX+OnlineAnalysis`) systems over the LAN (`_dxcontrol._tcp.local`), manage continuous and event-driven recording with rich test-cell metadata, monitor live scalar/vector-max channels over **DXNet** (`_dxnet._tcp.local`), and export timestamped operator audit trails.

> [!TIP]
> New to DXNet Control? Follow the **[DXNet Control Quick Start Guide](quick-start.md)** to test offline with the built-in Demo Test Cell or connect to a live DX+ acquisition system.

---

## System Overview

```mermaid
flowchart LR
    subgraph Hosts["APEX DX+ Acquisition & Analysis Hosts"]
        CTRL["Remote Control Server<br/>(_dxcontrol._tcp.local :27100+)"]
        DXNET["DXPNet Telemetry Publisher<br/>(_dxnet._tcp.local :27126+)"]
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

- **Windows & Android Distribution**: Available via **Microsoft Store** (`APEXTesting.DXNet-Ctrl`) and **Google Play** (`com.apextesting.dxnetcontrol`), plus optional unpackaged Windows portable builds for offline test-cell workstations.
- **Operator-Approved Remote Control**: Connects to DX+ hosts over `_dxcontrol._tcp.local`, triggers a desktop approval prompt on the DX+ host showing the remote operator's username and device, and automatically releases control on disconnect.
- **Persistent DAQ Control Dock**: Always-visible top bar across **`Control`**, **`Data`**, and **`Log`** tabs with deterministic state-gated **Start/Stop**, **Record/Stop**, **Event/Next**, 4-digit **Event #** spinner, quick **Event Flags** (`A` Accel, `D` Decel, `T` Transient, `S` Steady State, plus custom/comma-separated flags), and full **Test Cell Event Metadata**.
- **Multi-System Fleet Dashboard**: Target all or selected systems simultaneously, monitor per-host event numbers, live write rates (`MB/s`), available storage bars, component statuses, and jump directly into linked DXNet telemetry streams.
- **Live Scalar Telemetry Displays (`Data` Tab)**: Monitor time-domain Raw or EU Scaled channels (and per-frame maxima of dynamic vector channels) using 5 hardware-accelerated widgets (`Digital Readout`, `Speedometer Dial`, `Thermometer Gauge`, `Bar Gauge`, `LED Widget`) with custom limits, `Reset Min/Max`, **Clear** (remove all plots), and Pause/Resume.
- **Operator Audit & Event Log (`Log` Tab)**: Automatically records every command, approval, state change, event marker, and error with category filters, search, `Errors Only`, and **CSV / Text Report** export.

---

## Documentation Guides

| Guide | Topics Covered |
| :--- | :--- |
| **[Quick Start Guide](quick-start.md)** | Installing DXNet Control, launching the offline Demo Test Cell, connecting to a live DX+ host with approval, running acquisition/events, and adding telemetry widgets |
| **[Fleet Control, Recording & Events](fleet-control-and-events.md)** | LAN mDNS discovery (`_dxcontrol._tcp.local`), manual connections, host approval, fleet targeting, Persistent DAQ Dock, Continuous vs Event-Only modes, Event Metadata, and component health |
| **[Live Telemetry & Operator Audit Log](telemetry-and-audit-log.md)** | Connecting `_dxnet._tcp.local` and linked transmitters, channel picking, all 5 scalar widgets, custom limits, `Reset Min/Max` & `Clear`, Audit Log filtering/export, themes, and network ports |
| **[Privacy Policy](../Release%20Policies/privacy-policy.md)** | Local-only LAN control & telemetry, zero cloud tracking, local audit log & workspace storage, Android/Windows permissions, and data deletion |
