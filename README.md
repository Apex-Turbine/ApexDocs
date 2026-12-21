# Overview

![APEX](assets/images/apex-logo-dark.svg)

Welcome to the unified user and developer documentation portal for **APEX** (`APEX Testing Technologies`) acquisition systems, dynamic signal analysis suites, finite-element sensor optimization tools, and software developer kits.

Browse all suites and companion apps on the **[Products](PRODUCTS.md)** page, explore the full documentation tree in the **[Index](DOC_INDEX.md)**, jump directly to any Quick Start Guide below, or download compiled offline PDF manuals.

---

## Downloadable PDF Manuals

Every product suite is compiled into a printable, self-contained PDF manual hosted directly from this portal:

| Product Suite | Coverage | Download |
| :--- | :--- | :--- |
| **APEX DS Suite** | DS Acquisition, DR Remote, DM Automation, DO Output & Hardware Drivers | **[DS.pdf](pdf/DS.pdf)** |
| **APEX DX** | Post-Test Data Visualization, Processing, Filtering & Limits Analysis | **[DX.pdf](pdf/DX.pdf)** |
| **APEX GageMap Suite** | GageMap Classic (`GM`), `GMx`, `GmScript`, `GM Theory`, `SDRFM` & `SDR Converter` | **[GageMap.pdf](pdf/GageMap.pdf)** |
| **APEX DX+ Platform** | `DX+DAQ`, Online & Offline Analysis, Viewers, `DB Manager` & `DXNet` Bridges | **[DX-Plus.pdf](pdf/DX-Plus.pdf)** |
| **DXNet-Rx** | Cross-Platform Windows & Android Live Telemetry Viewer (`9` Plot Types, Multi-Page Dashboards & Global Limits) | **[DXNet-Rx.pdf](pdf/DXNet-Rx.pdf)** |
| **DXNet Control** | Cross-Platform Windows & Android Remote `DX+` Fleet Control, Event Recording, Scalar Telemetry & Audit Logging | **[DXNet-Control.pdf](pdf/DXNet-Control.pdf)** |
| **Custom Development & APIs** | `DS-API` (`C++`, `MATLAB`, `Python`) & `Phoenix API` (`C++`, `Python`) | **[Custom-Development.pdf](pdf/Custom-Development.pdf)** |
| **APEX License Manager (`ApexLM`)** | Workstation & Floating Server Daemons, CLI Tools, Web Admin UI & Reservations | **[License-Manager.pdf](pdf/License-Manager.pdf)** |
| **Software Release Policies & SLA** | Distribution, 18-Month Lifecycle, System Requirements, Maintenance & End-User SLA | **[Release-Policies.pdf](pdf/Release-Policies.pdf)** |

---

## Ecosystem Overview

```mermaid
flowchart LR
    subgraph Acq["Real-Time Acquisition & Control"]
        DS["APEX DS / DR / DM / DO<br/>(DS Suite & Drivers)"]
        DXP_DAQ["DX+ DAQ & Online Analysis"]
    end

    subgraph Bridges["Plant & External Integration"]
        OPC["DXNet Bridge (OPC-UA)"]
        PLC["DXNet Bridge (PLC)"]
        API["Custom Apps & Plugins<br/>(DS-API & Phoenix API)"]
    end

    subgraph Storage["Files & Databases"]
        FILES[".rwx / .pkx / .datx / .h5"]
        DB["DXDB (.dxdb) / PostgreSQL"]
    end

    subgraph Engineering["Visualization, Companion Apps & FE Post-Processing"]
        DX["APEX DX"]
        VIEW["DX+ Viewers, DXNet-Rx & DXNet Control<br/>(Desktop, Microsoft Store & Android)"]
        GM["GageMap Suite<br/>(GM / GMx / GmScript / SDRFM / SDR Converter)"]
    end

    DS --> FILES
    DS <--> API
    DXP_DAQ --> FILES
    DXP_DAQ --> DB
    DXP_DAQ <--> OPC
    DXP_DAQ <--> PLC
    DXP_DAQ <--> API
    FILES --> DX
    FILES --> VIEW
    DB --> VIEW
    GM --> API
```

---

## Licensing & Obtaining APEX Software

- **Enterprise Suites & Developer SDKs** (`DS`, `DX`, `GageMap`, `DX+`, `DS-API`, `Phoenix API`): Licensed through quote-based enterprise agreements managed by **APEX License Manager (`ApexLM`)**. Available as **Perpetual** or **Term** licenses in **Node-Locked (Workstation)** or **Floating Network** configurations (with up to **30-day offline reservations** for field use). Every new purchase includes **1 year of Software Maintenance**. Visit **[https://apexturbine.com/](https://apexturbine.com/)** or manage entitlements and download releases in the **[APEX User Portal](https://users.apexturbine.com/)**.
- **Companion Mobile & Desktop Apps** (**DXNet-Rx** and **DXNet Control**): Available **free** on the **Microsoft Store** (Windows 10/11) and **Google Play** (Android 7.0+). No separate client license is required on viewing or controlling devices—simply connect to licensed **APEX DX+** systems on your local network or evaluate offline using built-in **Demo Mode**.

---

## DS — Data Acquisition & Telemetry Suite

The **APEX DS** family provides synchronized multi-chassis dynamic data acquisition (`DS`), remote engineering display stations (`DR`), distributed `N:M` cluster and batch CLI automation (`DM`), real-time digital-to-analog waveform output (`DO`), and `30+` hardware driver modules (`Drivers`).

- **[DS Quick Start Guide](DS/quick-start.md)** · **[DS Master Documentation](DS/README.md)** · **[DS PDF Manual](pdf/DS.pdf)**
- **Applications & Drivers**: [APEX DS](DS/DS/README.md) · [APEX DR](DS/DR/README.md) · [APEX DM](DS/DM/README.md) · [APEX DO](DS/DO/README.md) · [Hardware Drivers](DS/Drivers/README.md)

---

## DX — Data Explorer

**APEX DX** is the high-speed post-test dynamic signal explorer and workflow designer for aeromechanics, rotating machinery, FFT/order tracking, parameter merging, and scope-limit evaluation over `.rwx`, `.pkx`, `.datx`, `.raw`, and `.pks` runs.

- **[DX Quick Start Guide](DX/quickstart.md)** · **[DX Master Documentation](DX/README.md)** · **[DX PDF Manual](pdf/DX.pdf)**
- **Core References**: [Overview](DX/overview.md) · [Licensing (`ApexLM` & FlexNet)](DX/licensing.md) · [DX Designer](DX/design.md) · [DX Viewer](DX/view.md) · [Data Formats](DX/formats.md)

---

## GageMap — Finite-Element Sensor & Fatigue Suite

**APEX GageMap** converts ANSYS, ABAQUS, and NASTRAN finite-element models into reduced `.sdr` representations (`SDR Converter`), inspects and trims reduced models (`SDRFM`), optimizes sensor placement and evaluates HCF fatigue margins (`GM` / `GMx`), and automates workflows in Lua (`GmScript`), backed by the `GM Theory` reference manual.

- **[GageMap Quick Start Guide](GageMap/quick-start.md)** · **[GageMap Master Documentation](GageMap/README.md)** · **[GageMap PDF Manual](pdf/GageMap.pdf)**
- **Suite Manuals**: [GageMap Classic (`GM`)](GageMap/GM/README.md) · [GageMap Next Gen (`GMx`)](GageMap/GMx/README.md) · [GmScript](GageMap/GmScript/README.md) · [GM Theory](GageMap/GM%20Theory/README.md) · [SDRFM](GageMap/SDRFM/README.md) · [SDR Converter](GageMap/SDR%20Converter/README.md)

---

## DX+ — Modern Acquisition, Streaming & Analytics Platform

**APEX DX+** is the next-generation acquisition and analytics suite backed by open DXDB (`.dxdb`), PostgreSQL, and `.h5`/`.datx`/`.rwx` storage. It encompasses `DX+DAQ`, `DX+OnlineAnalysis`, `DX+OfflineAnalysis`, `DX+RemoteViewer`, `DX+DataViewer`, `DB Manager`, and `DXNet` OPC-UA & PLC industrial bridges.

- **[DX+ Quick Start Guide](DX+/quick-start.md)** · **[DX+ Master Documentation](DX+/README.md)** · **[DX+ PDF Manual](pdf/DX-Plus.pdf)**
- **Applications**: [DX+DAQ](DX+/DX+DAQ/README.md) · [DX+OnlineAnalysis](DX+/DX+OnlineAnalysis/README.md) · [DX+OfflineAnalysis](DX+/DX+OfflineAnalysis/README.md) · [DX+Viewer](DX+/DX+Viewer/README.md) ([Remote Viewer](DX+/DX+Viewer/DX+RemoteViewer/README.md) · [Data Viewer](DX+/DX+Viewer/DX+DataViewer/README.md))
- **Tools & Services**: [DB Manager](DX+/Tools/DB%20Manager/README.md) · [DXNet Bridge (OPCUA)](DX+/Services/DXNet%20Bridge%20%28OPCUA%29/README.md) · [DXNet Bridge (PLC)](DX+/Services/DXNet%20Bridge%20%28PLC%29/README.md) · [Installation & Licensing](DX+/introduction/installing-and-licensing.md)

---

## DXNet-Rx — Cross-Platform Live Telemetry Viewer (Windows & Android)

**DXNet-Rx** is the cross-platform Windows and Android live telemetry companion for **APEX DX+**. Connect to one or more **DXNet** publishers via automatic LAN discovery or manual `tcp://`/`ws://`, collapse 1,000+ multi-stage channels under shared physical origins, monitor Global Limits with 3-second peak-hold decay, and arrange up to 16 live plots per page across 9 visualization types.

- **[DXNet-Rx Quick Start Guide](DXNet-Rx/quick-start.md)** · **[DXNet-Rx Master Documentation](DXNet-Rx/README.md)** · **[DXNet-Rx PDF Manual](pdf/DXNet-Rx.pdf)**
- **User Guides**: [Connecting & Browsing Streams](DXNet-Rx/connecting-and-streams.md) · [Plots & Multi-Page Dashboards](DXNet-Rx/plots-and-dashboards.md) · [Limits, Themes & Settings](DXNet-Rx/limits-and-settings.md) · [Privacy Policy](Release%20Policies/privacy-policy.md)

---

## DXNet Control — Cross-Platform Remote DAQ Control & Monitor (Windows & Android)

**DXNet Control** is the cross-platform Windows and Android remote test-cell controller for **APEX DX+**. Discover remote control hosts on your LAN, perform operator-approved handshakes, control one or more DAQ hosts from the Persistent DAQ Control Dock (`Start/Stop`, `Record/Stop`, `Event/Next`, 4-digit Event # & flags, Event Metadata), display live scalar telemetry widgets from **DXNet** streams, and export filterable Operator Audit Logs.

- **[DXNet Control Quick Start Guide](DXNet-Control/quick-start.md)** · **[DXNet Control Master Documentation](DXNet-Control/README.md)** · **[DXNet Control PDF Manual](pdf/DXNet-Control.pdf)**
- **User Guides**: [Fleet Control, Recording & Events](DXNet-Control/fleet-control-and-events.md) · [Live Telemetry & Operator Audit Log](DXNet-Control/telemetry-and-audit-log.md) · [Privacy Policy](Release%20Policies/privacy-policy.md)

---

## Custom Development — Developer APIs & SDKs

Build custom file converters, live acquisition clients, automated test-stand controllers, composable streaming pipelines, database readers/writers, and C++ plugins using **DS-API** (C/C++, 64-bit MATLAB, Python) and **Phoenix API** (C++20, `phoenixpy` Python), including complete developer licensing details.

- **[Custom Development Quick Start Guide](Custom%20Development/quick-start.md)** · **[Custom Development Master Documentation](Custom%20Development/README.md)** · **[Custom Development PDF Manual](pdf/Custom-Development.pdf)**
- **SDKs**: [DS-API (`C++`, `MATLAB`, `Python`)](Custom%20Development/DS-API/README.md) · [Phoenix API (`C++`, `Python`)](Custom%20Development/Phoenix%20API/README.md) · [End-User API & Format SLA](Release%20Policies/software-license-agreement.md)

---

## APEX License Manager — Licensing, Floating Servers & Reservations

**APEX License Manager (`ApexLM`)** replaces legacy FLEXlm (`lmgrd`, **discontinued as of October 2027**) across all **APEX** applications and SDKs. Deploy node-locked workstation services (`LOCAL`), central floating license servers (`SERVER` + `PASSTHROUGH`), local Web Admin UI dashboards (`27887` / `27888`), CLI automation (`ApexLM_CLI` / `ApexLM_Server_CLI`), and 30-day offline license reservations (`Reserve`).

- **[License Manager Quick Start Guide](License%20Manager/quick-start.md)** · **[License Manager Master Documentation](License%20Manager/README.md)** · **[License Manager PDF Manual](pdf/License-Manager.pdf)**
- **Administration Guides**: [Workstation Daemon & Floating Server Setup](License%20Manager/setup-and-server.md) · [CLI Tools Reference](License%20Manager/cli-reference.md) · [Web Admin UI, Configuration & Reservations](License%20Manager/web-ui-and-reservations.md)

---

## Software Release Policies, System Requirements & Legal (`SLA`)

Official **APEX** software distribution policy, **18-month version maintenance lifecycle** and update mandate, **64-bit `x86-64` / mandatory `AVX2`** hardware and RAM sizing guidelines, Windows primary OS & Linux support matrix, Software Maintenance & ticket/telephone support SLAs, and the exhaustive **Software License Agreement** governing end-user software, developer APIs, and APEX data formats.

- **[Release Policies & 18-Month Lifecycle](Release%20Policies/README.md)** · **[Software License Agreement (`SLA`)](Release%20Policies/software-license-agreement.md)** · **[Release Policies PDF Manual](pdf/Release-Policies.pdf)**
- **Policies & Requirements**: [System Requirements (`AVX2`, RAM & OS)](Release%20Policies/system-requirements.md) · [Maintenance & Support Policy](Release%20Policies/maintenance-and-support.md) · [Privacy Policy (DXNet Apps)](Release%20Policies/privacy-policy.md)

<!-- maintainer-only-start -->
---

## Building & Publishing Documentation (GitHub Pages)

> [!NOTE]
> This repository is hosted directly on **GitHub Pages** from the **`main` branch root (`/`)** at **`https://docs.apexturbine.com/`** (`CNAME` + `.nojekyll`). When Markdown sources or submodules change, rebuild the static HTML site and PDF artifacts locally using the build script and push to `main`.

### Prerequisites

1. **Python 3.11+** with packages from `requirements.txt`:
   ```powershell
   py -3.13 -m pip install --upgrade pip
   py -3.13 -m pip install -r requirements.txt
   ```
2. **Headless browser for Playwright PDF & favicon rendering**:
   - **Windows**: Uses Playwright Chromium if installed, or automatically falls back to **Microsoft Edge**.
   - **Linux / macOS**: Run `python3 -m playwright install chromium` once.

### Build & Push Procedure

1. **Pull latest `main` and update submodules**:
   ```powershell
   git checkout main
   git pull origin main
   git submodule update --init --recursive --remote
   ```
2. **Build PDFs, favicons, and the GitHub Pages web root**:
   ```powershell
   # Windows (direct Python or PowerShell wrapper)
   py -3.13 build_docs.py
   .\build.ps1

   # Linux / macOS
   ./build.sh
   ```
   This compiles all 9 downloadable PDFs into `pdf/*.pdf`, generates `favicon.ico` and `assets/images/favicon.png` from the APEX logo, and builds/validates (`--strict`) the GitHub Pages HTML site at the repository root (`index.html`, `404.html`, `pages/`, `assets/`, `search/`).
3. **Commit and push to `main` to publish**:
   ```powershell
   git add -A
   git commit -m "docs: rebuild HTML and PDF documentation"
   git push origin main
   ```
   GitHub Pages automatically serves the updated `index.html`, subpages under `pages/`, and downloadable manuals under `pdf/` at **`https://docs.apexturbine.com/`**.

See **[`deployment/README.md`](deployment/README.md)** for full details on build flags (`-SkipPdf`, `-PdfOnly`, `--standalone-html`) and submodule workflows.
<!-- maintainer-only-end -->
