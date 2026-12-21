# Licensing: APEX License Manager (ApexLM) & Legacy FlexNet

> [!WARNING]
> **Legacy FLEXlm / FlexNet Discontinuation — October 2027**
> Legacy licensing powered by **FLEXlm / FlexNet** (`lmgrd`, `lmtools`, `lmutil`, `.lic` files, and `27000@host` servers) will be **discontinued as of October 2027**. All product versions going forward will exclusively use **[APEX License Manager](../../License%20Manager/README.md)** (`ApexLM`).

GageMap Classic (`GM`) uses **[APEX License Manager (ApexLM)](../../License%20Manager/README.md)** for all current releases (legacy **FlexNet Publisher** remains documented below for older deployments retiring in October 2027).

---

## Quick Start: Obtaining & Loading an APEX License File

1. **Locate your Host ID:** Open the **ApexLM Web Admin UI** at **`http://127.0.0.1:27887/`** (or click **Configure** in the startup dialog) and copy your workstation's **Host ID** (or download the license request file).
2. **Request your license:** Log in to the **APEX User Portal** ([https://users.apexturbine.com/](https://users.apexturbine.com/)) or contact `support@apexturbine.com` with your Host ID to receive your **APEX license file**.
3. **Load & verify:** In **`http://127.0.0.1:27887/`**, upload the APEX license file under **Configuration** (for `LOCAL` mode) or enter your central floating server address (for `PASSTHROUGH` mode), then confirm `GM` / `VIRTUAL-MODELS` or module seats appear as active.

---

## APEX License Manager (ApexLM)

Modern GageMap (`GM`) releases connect automatically to the local **APEX License Manager** service (`127.0.0.1:27884`) using your license category (`ANALYSIS`). For full setup and troubleshooting instructions, see [Workstation & Server Setup](../../License%20Manager/setup-and-server.md) and the [CLI Reference](../../License%20Manager/cli-reference.md).

### Operating Modes

| Mode | Description |
| --- | --- |
| **LOCAL** | Local service binds to `127.0.0.1` (`27884`) and validates your node-locked **APEX license file** bound to the workstation's **Host ID**. |
| **PASSTHROUGH** | Local service listens on `127.0.0.1` (`27884`) and forwards license checkouts to a central floating `SERVER`. Supports **offline reservations for up to 30 days** via the **Reserve** tab ([Web UI & Reservations](../../License%20Manager/web-ui-and-reservations.md)). |
| **SERVER** | Central license server accepting incoming requests from remote `PASSTHROUGH` workstations on `APEXLM_SERVER_LISTEN` (`27886`). Direct application connections to `SERVER` are rejected; administration remains local (`127.0.0.1`). |

### Network Ports & Management Web UI

Ports can be customized via system environment variables or a local `.env` / `.env.apexlm` file in the application directory:

| Port / URL | Variable | Purpose |
| --- | --- | --- |
| `http://127.0.0.1:27887/` | `APEXLM_MANAGEMENT_PORT` / `APEXLM_ADMIN_PORT` | **Local Web Admin UI** (tabs: Overview, Usage, Clients, Reserve, Configuration, Records, Log, Audit). |
| `http://127.0.0.1:27888/` | `APEXLM_SERVER_MANAGEMENT_PORT` / `APEXLM_SERVER_ADMIN_PORT` | **Server Web Admin UI** on dedicated floating license server hosts. |
| `27884` | `APEXLM_PORT` | Local workstation ApexLM client port. |
| `27885` | `APEXLM_SERVER_PORT` | Central server service port. |
| `27886` | `APEXLM_SERVER_LISTEN` | Server external listen port for remote `PASSTHROUGH` workstations. |

> [!NOTE]
> The local Web UI is accessible on loopback (`127.0.0.1`) only and requires no separate login token on the host machine.

### GageMap (`GM`) Token Pool vs. Module Licenses

Under ApexLM, GageMap Classic supports both **shared `ANALYSIS` token-pool licensing** (`VIRTUAL-MODELS`) and **per-module licenses** (`GM_BASE` / `GM_PRO` and individual module entitlements):

| Application / Feature | Type / Token Cost | Scope & Capabilities |
| --- | --- | --- |
| `GM` (App) / `VIRTUAL-MODELS` | Shared Token Pool (`ANALYSIS`, 10 tokens) | Base GageMap license covering model loading, visualization, animation, and grouping. |
| `GM_BASE` / `GM_PRO` | Base / Bundle Seat | Core GageMap seat; bundle seats (`GM_PRO`) automatically unlock included module features. |
| `GM_OPTIMIZER` (`PRETEST`) | Module License | Pre-Test Optimization (quantity and placement optimization). |
| `GM_FATIGUE` (`FATIGUE` / `BASIC_FATIGUE`) | Module License | High-Cycle Fatigue (HCF) Assessment, Goodman/Haigh diagrams, and Mean Stress Alignment. |
| `GM_CSS` (`CSS`) | Module License | Cyclic Symmetry Solutions (harmonic index mode expansion and phase search). |
| `GM_TIP_TIMING` (`GM_NSMS`) | Module License | Non-Intrusive Stress Measurement System (NSMS) / Tip-Timing spot probe modeling and deflection limits. |
| `GM_SCRIPTING` (`GMSCRIPT`) | Companion App / Module | Batch Lua scripting via [GmScript](../GmScript/install.md). |
| `SDRFM` / `SDRDUMP` | Companion Apps | Standalone [SDR File Manager](../SDRFM/README.md) and SDR Dump utility. |
| `CUST_MODELING` / `VALIDATION` | Legacy Module Gates | User-defined shape import/export and displacement/vibrometry model validation. |

> [!IMPORTANT]
> **Version Check:** Your installed `GM` version must not exceed the maximum `YYYY.MM` version authorized in your **APEX license file**. A background heartbeat monitors server connectivity (default 30 s interval, 300 s reconnect timeout).

---

## Legacy FlexNet Publisher *(Discontinued October 2027)*

For customer environments still running **FlexNet Publisher** (`FLEXnet` version 11.4), GageMap Classic reads the license path or server address from:

- **Application Setting**: Configured via **License Product** dialog (saved in user settings).
- **Environment Variables**: `GAGEMAP_FLEX_SERVER` (primary for `GM`, `SDRFM`, and `SDRDump`) or `LM_LICENSE_FILE`.
- **Standard Server Format**: `27000@host` (e.g., `27000@license-server.company.com`) or a local `.lic` file path.

### LMUtils Command-Line & GUI Utilities

The full *FLEXnet Licensing End User Guide* is installed with the APEX `LMUtils` package (`Start > All Programs > APEX > LMUtils > PDF Documentation` on Windows, or `/opt/APEX/doc/LicensingEndUserGuide.pdf` on Linux). Commonly used utilities include:

- `lmborrow` — Supports offline license borrowing.
- `lmdiag` — Diagnoses license checkout problems.
- `lmdown` — Shuts down the license server.
- `lmgrd` — Starts the FlexNet license server daemon.
- `lmhostid` — Reports the Host ID of a system.
- `lminstall` — Converts license files between formats.
- `lmpath` — Controls license file search path settings.
- `lmremove` — Releases a hung license back to the free pool.
- `lmreread` — Causes `lmgrd` to reread the license file and restart vendor daemons.
- `lmstat` — Displays current license server and feature checkout status.
- `lmswitch` *(Linux only)* — Controls debug log location and size.
- `lmswitchr` — Switches the report log to a new file.
- `lmtools` *(Windows only)* — Graphical utility for managing all aspects of the license server, including installing a Windows Service for automatic startup.
- `lmutil` — Unified wrapper for all FLEXnet licensing utilities.
- `lmver` — Reports the FLEXnet version of a library or binary file.

> [!NOTE]
> Legacy APEX FlexNet deployments use **FLEXnet version 11.4**. Earlier FlexNet servers must upgrade `lmgrd` (included in the application's `licenses` directory) to run the APEX vendor daemon alongside older vendor daemons (v11.4 or lower).
