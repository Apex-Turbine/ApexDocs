# Licensing: APEX License Manager (ApexLM) & Legacy FlexNet

> [!WARNING]
> **Legacy FLEXlm / FlexNet Discontinuation — October 2027**
> Legacy licensing powered by **FLEXlm / FlexNet** (`lmgrd`, `lmtools`, `lmutil`, `.lic` files, and `27000@host` servers) will be **discontinued as of October 2027**. All product versions going forward will exclusively use **[APEX License Manager](../../License%20Manager/README.md)** (`ApexLM`).

GageMap Next Gen (`GMx`) uses **[APEX License Manager (ApexLM)](../../License%20Manager/README.md)** for all current releases (legacy **FlexNet Publisher** remains documented below for older deployments retiring in October 2027).

---

## Quick Start: Obtaining & Loading an APEX License File

1. **Locate your Host ID:** Open the **ApexLM Web Admin UI** at **`http://127.0.0.1:27887/`** (or click **Configure** in the startup dialog) and copy your workstation's **Host ID** (or download the license request file).
2. **Request your license:** Log in to the **APEX User Portal** ([https://users.apexturbine.com/](https://users.apexturbine.com/)) or contact `support@apexturbine.com` with your Host ID to receive your **APEX license file**.
3. **Load & verify:** In **`http://127.0.0.1:27887/`**, upload the APEX license file under **Configuration** (for `LOCAL` mode) or enter your central floating server address (for `PASSTHROUGH` mode), then confirm `GMx` / `VIRTUAL-MODELS` or module seats appear as active.

---

## APEX License Manager (ApexLM)

`GMx` connects automatically to the local **APEX License Manager** service (`127.0.0.1:27884`) using your license category (`ANALYSIS`). See [Workstation & Server Setup](../../License%20Manager/setup-and-server.md) and the [CLI Reference](../../License%20Manager/cli-reference.md) for deployment steps.

### Operating Modes

| Mode | Description |
| --- | --- |
| **LOCAL** | Connects exclusively to `127.0.0.1:27884` using a node-locked **APEX license file** bound to your workstation's **Host ID**. |
| **PASSTHROUGH** | Connects locally on `127.0.0.1:27884` and forwards license checkouts to a central floating `SERVER`. Supports **offline reservations for up to 30 days** via the **Reserve** tab ([Web UI & Reservations](../../License%20Manager/web-ui-and-reservations.md)). |
| **SERVER** | Hosts floating entitlements on `APEXLM_SERVER_LISTEN` (`27886`) for remote `PASSTHROUGH` workstations. Direct client application connections to `SERVER` are rejected. |

### Network Ports & Local Web Management Portal

Ports can be configured via environment variables or a local `.env` / `.env.apexlm` file next to the application executable:

| Port / URL | Environment Variable | Purpose |
| --- | --- | --- |
| `http://127.0.0.1:27887/` | `APEXLM_MANAGEMENT_PORT` / `APEXLM_ADMIN_PORT` | **Local Web Admin UI** (Overview, Usage, Clients, Reserve, Configuration, Records, Log, Audit). |
| `http://127.0.0.1:27888/` | `APEXLM_SERVER_MANAGEMENT_PORT` / `APEXLM_SERVER_ADMIN_PORT` | **Server Web Admin UI** for central floating license server administration. |
| `27884` | `APEXLM_PORT` | Local workstation ApexLM client port. |
| `27885` | `APEXLM_SERVER_PORT` | Central server service port. |
| `27886` | `APEXLM_SERVER_LISTEN` | Server external listen port for remote `PASSTHROUGH` workstations. |

### GMx Token Pool vs. Module Licenses

`GMx` supports both the **shared `ANALYSIS` token pool** (`VIRTUAL-MODELS`) and **per-module licenses** (`GM_BASE` / `GM_PRO` and individual module entitlements):

| Application / Feature | Type / Token Cost | Capabilities Covered |
| --- | --- | --- |
| `GMx` (App) / `VIRTUAL-MODELS` | Shared Token Pool (`ANALYSIS`, 10 tokens) | Required base feature enabling `GMx` startup, `.gmp`/`.sdr` project loading, 3D visualization, grouping, and animation. |
| `GM_OPTIMIZER` | Module / Bundle Feature | **Sensors Tab Optimization**: Quantity optimizer (`.gmo`) and genetic sensor placement optimization ([task_optimize.md](task_optimize.md)). |
| `GM_FATIGUE` | Module / Bundle Feature | **Fatigue Tab Assessments**: Goodman/Haigh constant-life diagrams, group assignments (`.gml`/`.gmm`), modal scale factor limits, and sensor limit/ratio reports ([task_fatigue.md](task_fatigue.md)). |
| `GM_CSS` | Module / Bundle Feature | Cyclic symmetry mode handling and phase search ([task_cssPhaseSearch.md](task_cssPhaseSearch.md)). |
| `GM_TIP_TIMING` | Module / Bundle Feature | Tip-timing / NSMS spot-probe sensor modeling ([tiptiming.md](tiptiming.md)). |
| `ANSYS_CONVERTER`, `ABAQUS_CONVERTER`, `NASTRAN_CONVERTER` | Converter Entitlements | FE-to-SDR conversion via `SdrConverter` ([SDR Converter](../SDR%20Converter/README.md)). |

#### Custom Fatigue Library Support & Licensing

`GMx` supports user-compiled **Custom Fatigue Assessment Libraries** (`.dll` on Windows, `.so` on Linux) for custom temperature interpolation and limit-curve calculations:

- Custom fatigue libraries are configured under **File > Preferences > Fatigue** and enabled on a per-session basis in the **Fatigue** tab via **Use Custom Fatigue Library** (see [Custom Fatigue Library Support](custom_fatigue_library_support.md)).
- No separate ApexLM feature seat is required to load a custom plugin beyond your active `GMx` / fatigue license (`VIRTUAL-MODELS` / `GM_FATIGUE`). Upon selection, `GMx` validates the library automatically before enabling custom fatigue calculations.

> [!NOTE]
> When a bundle seat (such as `GM_PRO`) is checked out, all included module features are unlocked automatically for the active session.

---

## Legacy FlexNet Publisher *(Discontinued October 2027)*

For legacy FlexNet deployments (`FLEXnet` version 11.4), `GMx` uses:

- **GUI Configuration**: **File > License Product** (`License File` or `License Server`, which also displays the system Host ID).
- **Environment Variables**: `GM_FLEX_SERVER` (or `LM_LICENSE_FILE`), typically set to `27000@host` or the full path to a `.lic` file.

### LMUtils Reference

The *FLEXnet Licensing End User Guide* is available via `Start > All Programs > APEX > LMUtils > PDF Documentation` (Windows) or `/opt/APEX/doc/LicensingEndUserGuide.pdf` (Linux). Standard utilities include:

- `lmborrow` — Supports license borrowing.
- `lmdiag` — Diagnoses license checkout problems.
- `lmdown` — Shuts down the license server.
- `lmgrd` — Starts the FlexNet license server.
- `lmhostid` — Reports the system Host ID.
- `lminstall` — Converts license files between formats.
- `lmpath` — Controls license file path settings.
- `lmremove` — Releases a hung license to the pool of free licenses.
- `lmreread` — Causes the license daemon to reread the license file and start new vendor daemons.
- `lmstat` — Displays license server and checkout status.
- `lmswitch` *(Linux only)* — Controls debug log location and size.
- `lmswitchr` — Switches the report log to a new file name.
- `lmtools` *(Windows only)* — Graphical license server manager (including Windows Service setup).
- `lmutil` — Combined CLI wrapper for all FLEXnet utilities.
- `lmver` — Reports the FLEXnet version of a library or binary file.

> [!NOTE]
> Legacy APEX products use **FLEXnet version 11.4**. Sites running older FlexNet servers may need to update `lmgrd` (found in the application's `licenses` directory) to serve the APEX vendor daemon alongside existing daemons of version 11.4 or lower.
