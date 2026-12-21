# APEX Data Acquisition & Telemetry Suite (`DS`)

The **APEX DS** suite provides synchronized multi-chassis dynamic data acquisition, real-time display, distributed cluster automation, analog waveform replay, and hardware-accelerated post-processing for turbomachinery, structural dynamics, acoustics, and high-speed test cells.

> [!TIP]
> New to APEX DS? Start with the **[APEX DS Quick Start Guide](quick-start.md)** to configure a simulated or hardware run, view plots, and record `.rwx` / `.pkx` files in minutes.

## Suite Components

| Component | Role | Documentation |
| :--- | :--- | :--- |
| **APEX DS** | Primary data acquisition server and local engineering/configuration workstation (`ds` / `SR` stream recorder). | [APEX DS Manual](DS/README.md) |
| **APEX DR** | Remote network display client for live time-domain, FFT, Campbell, orbit, and parameter plots with multi-page layouts. | [APEX DR Manual](DR/README.md) |
| **APEX DM** | Distributed cluster manager, batch automation controller (`DM-cmd`), and command-line utilities (`dsdiscoverapp`, `dscalapp`, `dsrecordapp`, `dscontrolapp`). | [APEX Data Manager](DM/README.md) |
| **APEX DO** | Real-time Digital-to-Analog (D2A) waveform replay and live stream output utility for NI PXI/PXIe and Linux Contec cards. | [APEX Data Output](DO/README.md) |
| **Device Drivers** | Vendor hardware support, local and remote chassis deployment, and per-vendor channel licensing guides. | [Hardware Device Drivers](Drivers/README.md) |

> [!NOTE]
> **APEX DV & APEX DX / DX+**
> **APEX DV (Data Viewer)** uses the APEX file-playback and plot visualization model for reviewing recorded `.rwx`, `.pkx`, `.raw`, and `.pks` runs offline (without live hardware acquisition). For full offline dynamic signal analysis, aeromechanics, rotating machinery, acoustics, parameter merging, and batch automation, see the **[APEX DX Documentation](../DX/README.md)**.

## System Architecture

```mermaid
flowchart LR
    HW["Acquisition Hardware (NI, VTI, GS, HGL, Telemetry, Scanners)"] --> DRV["Hardware Device Drivers"]
    DRV --> DS["APEX DS Acquisition Server"]
    DS <--> DM["DM Cluster Control (DM-cmd)"]
    DS <--> DR["APEX DR Remote UI"]
    DS --> NET["Network Stream Clients"]
    DS --> STORE[("Data Storage (.rwx, .rwz, .pkx, .datx, .raw, .pks)")]
    NET -. "Live Raw Stream" .-> DO["APEX DO Analog Output"]
    STORE --> DO
    STORE --> DX["APEX DX / DX+ & APEX DV Analysis"]
```

- **Acquisition Layer ([Drivers](Drivers/README.md)):** DS connects to supported acquisition hardware through vendor device drivers. Legacy 32-bit vendor SDKs and remote chassis controllers are supported seamlessly as local or remote acquisition hosts (using TCP port `18400` for remote chassis streaming).
- **Control & Remote Display ([DM](DM/README.md) & [DR](DR/README.md)):** Clients discover DS instances via UDP/TCP (`10995`–`11004`), subscribe to live telemetry, or orchestrate synchronized multi-node `N:M` clusters.
- **Analog Output & Post-Processing ([DO](DO/README.md) & [DX](../DX/README.md)):** Recorded runs and live DS streams drive precision DAC hardware via **DO** or feed offline engineering toolkits in **APEX DX / DX+**.

## Data File Formats

> [!NOTE]
> All **APEX** file formats (`.rwx`, `.rwz`, `.pkx`, `.datx`, `.dspro`/`.drpro`/`.srpro`) and network protocols are documented solely for internal end-user use and cannot be used for commercial means without an explicit formal agreement with **APEX**. See the [Software License Agreement](../Release%20Policies/software-license-agreement.md).

| Format | Extension | Contents & Capabilities | Primary Writers / Readers |
| :--- | :--- | :--- | :--- |
| **APEX 3.0 Raw** | `.rwx` | Header, full DS setup and metadata, raw time-series waveforms, tachometer pulses, low-speed parameters, and optional seek index. | Written by `DS` / `SR`; read by `DO`, `DV`, `DX`, `DX+`, `datafile` |
| **APEX 3.0 Compressed Raw** | `.rwz` | Compressed variant of `.rwx` (requires `RWX_COMPRESSION` license option). | Written by `DS`; read by `DO`, `DV`, `DX`, `DX+` |
| **APEX 3.0 Processed / Peak** | `.pkx` | Setup metadata, block peak/RMS statistics, decimated time data, magnitude spectra, and FFT data. | Written by `DS`; read by `DV`, `DX`, `DX+` |
| **Legacy Raw** | `.raw` | Legacy 2.x unindexed binary raw time-domain format. | Legacy systems; read by `DO`, `DV`, `DX` |
| **Legacy Peak** | `.pks` | Legacy 2.x processed peak/statistics format. | Legacy systems; read by `DV`, `DX` |
| **DspCON DATX** | `.datx` / `.datx_index` | Brick time-domain data and index files without full DS project setup or low-speed external parameters. | Imported/replayed by `DO`, `DX`, `datxfile` |
| **Project Configuration** | `.dspro` / `.drpro` / `.srpro` | Plain-text project definitions storing hardware setup, calibration, display layouts, and recording rules for DS, DR, and SR. | Saved and loaded by `DS`, `DR`, `SR`, and `DM-cmd` |

## Licensing Overview

All current and future releases of the **APEX** suite use **[APEX License Manager (`ApexLM`)](../License%20Manager/README.md)**. Legacy **FLEXlm / FlexNet (`lmgrd`, `27000@host`)** licensing will be **discontinued as of October 2027**.

- **[APEX License Manager (`ApexLM`)](../License%20Manager/README.md):**
    - Runs as a local workstation service or central floating license server, exposing client communication on TCP port `27884` (`27885`/`27886` for floating license servers) and a local Web Admin UI at **`http://127.0.0.1:27887/`**.
    - Supports **`LOCAL`** (node-locked APEX license file bound to Host ID), **`PASSTHROUGH`** (connects to a central license server with offline reservations up to **30 days**), and **`SERVER`** (floating pool) modes.
    - Licenses cover applications (`DS`, `DR`, `DM`, `DSAPI`, `DV`, `DX`, `DX+`), per-vendor counted channel pools (`<VENDOR>_CHANNELS` with fallback to `ANY_CHANNELS`), shared `AEROPLOTS` display tokens, feature options (`PARAMETER_SERVER`, `RWX_COMPRESSION`, `DS_MANAGER`), and `ANALYSIS` tokens.
    - **Simulator Mode:** Running **APEX DS** in simulated input mode (`simul`) waives device channel and feature checkouts for evaluation and configuration testing.
- **Legacy FlexNet *(Discontinued October 2027)*:** Older builds use `lmgrd` / vendor daemon on port `27000@host` and legacy `.lic` files.

For step-by-step installation, policy, and licensing details, see:

- **[APEX License Manager Guide](../License%20Manager/README.md)** · **[Workstation & Server Setup](../License%20Manager/setup-and-server.md)** · **[CLI Reference](../License%20Manager/cli-reference.md)** · **[Web UI & Reservations](../License%20Manager/web-ui-and-reservations.md)**
- **[Software Release Policies, 18-Month Lifecycle & SLA](../Release%20Policies/README.md)**
- [APEX DS Installation Licensing](DS/installation/licensing.md) & [APEX DS Licensing Dialog](DS/interface/licensing.md)
- [APEX DR Installation Licensing](DR/installation/licensing.md) & [APEX DR Licensing Dialog](DR/interface/licensing.md)
- [APEX DM & DSAPI Licensing](DM/README.md#licensing)
- [APEX DX Licensing](../DX/licensing.md)
