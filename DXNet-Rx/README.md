# DXNet-Rx — Live Telemetry Viewer

**DXNet-Rx** is a cross-platform real-time telemetry and dynamic signal analysis viewer for **Windows** and **Android**. Built to scale smoothly across phones, tablets, and desktop engineering monitors, DXNet-Rx discovers and connects to one or more **APEX DX+** (**DXNet**) publishers over your LAN, collapses multi-stage processing pipelines onto shared origin channels, tracks global channel and modal limits, and renders up to **16 live plots per dashboard page** across multiple persistent pages.

> [!TIP]
> New to DXNet-Rx? Follow the **[DXNet-Rx Quick Start Guide](quick-start.md)** to toggle **Demo Mode** or connect to a live DX+ publisher in minutes.

---

## System Overview

```mermaid
flowchart LR
    subgraph Publishers["APEX DX+ Publishers (LAN)"]
        DAQ["DX+ DAQ / Online Analysis<br/>DXNet Transmitter (:27126+)"]
        MDNS["Automatic LAN Discovery<br/>(mDNS)"]
    end

    subgraph Client["DXNet-Rx (Windows & Android)"]
        SCAN["LAN mDNS Scanner &<br/>Manual TCP / WS Connect"]
        CAT["Origin-Collapsed<br/>Stream Browser (1,000+ Ch)"]
        PLOTS["Multi-Page Dashboards<br/>(9 Live Plot & Gauge Types)"]
        LIMITS["Global Limits Cache &<br/>Limits Inspector (3s Hold)"]
    end

    MDNS -->|"Auto-Discovery"| SCAN
    DAQ <-->|"DXNet Control & Binary Streaming"| SCAN
    SCAN --> CAT
    SCAN --> LIMITS
    CAT --> PLOTS
    LIMITS --> PLOTS
```

![DXNet-Rx Multi-Widget Live Telemetry Dashboard](images/dxnetrx-page.png)

---

## Key Capabilities

- **Windows & Android Distribution (Free Companion App)**: Available **free** via **Microsoft Store** (`APEXTesting.DXNet-Rx`) and **Google Play** (`com.apextesting.dxnetrx`). No separate client license is required on viewing devices—connect directly to licensed DX+ publishers or evaluate offline using the built-in **Demo Mode**.
- **Automatic LAN Discovery & Manual Connections**: Discovers **DXNet** publishers across active Wi-Fi and Ethernet adapters, supports `tcp://` and `ws://` transports with optional authentication, and automatically reconnects if a publisher restarts on a new port.
- **Origin-Collapsed Stream Catalog**: Groups Raw, EU Scaled, Server FFT, and nested `Statistics` / `Modal Limits` containers under shared physical origin channels with a collapsible **Filters** bar (live search, origin picker, default plot picker, and quick filter pills: `All`, `Plot`, `Alert`, `FFT`, `Stats`) and a **Data Source Selector**.
- **9 Live Visualizations**: `Strip Chart (Full / Decimated)`, `Scope (Single Message)`, `Spectral / FFT` (streamed Server FFT or on-device Hann-windowed FFT), `Session History`, `Digital Readout`, `Speedometer Dial`, `Thermometer Gauge`, `Bar Meter`, and `LED Bar / Status Lamp`.
- **Multi-Page Dashboards & Page-Scoped Clear**: Create and rename custom pages (up to 16 tiles each, with a dedicated **Rename Active Page** button next to **`+ Page`**) with persistent background subscriptions across page switches, **Pause/Resume** inspection, and a **Clear** button to remove plots on the **current page only** (preserving other pages).
- **Global Limits Monitoring**: Real-time `OK` / `WARN` / `ALERT` status badge with 3-second peak-hold decay and a dedicated **Limits Inspector**.

---

## Documentation Guides

| Guide | Topics Covered |
| :--- | :--- |
| **[Quick Start Guide](quick-start.md)** | Installing DXNet-Rx (free companion app), toggling **Demo Mode**, connecting to a live DX+ publisher, adding plots, and clearing the current page |
| **[Connecting & Browsing Streams](connecting-and-streams.md)** | Automatic LAN discovery, collapsible manual `tcp://`/`ws://` setup, authentication, collapsible **Filters** bar, searching 1,000+ channels, and Data Source Selection |
| **[Plots & Multi-Page Dashboards](plots-and-dashboards.md)** | All 9 plot & widget types, crosshair inspection, tile configuration, layout presets, persistent multi-page subscriptions, Pause/Resume, and Clear |
| **[Limits, Themes & Settings](limits-and-settings.md)** | Global Limits Cache, 3-second peak-hold decay, Limits Inspector, 5 visual themes, automatic workspace persistence, and network/firewall checklist |
| **[Privacy Policy](../Release%20Policies/privacy-policy.md)** | Local-only LAN telemetry, zero cloud tracking, local workspace persistence, Android/Windows permissions, and data deletion |
