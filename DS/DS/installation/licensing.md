# Software Licensing

After **APEX DS** software components are installed, operational entitlements must be available from either the modern **APEX License Manager (ApexLM)** service or (for legacy deployments) Flexera Software's **FlexNet** license manager.

## Suite Licensing Rules

The following application-specific rules apply across **APEX DS** and companion suite tools:

- **Simulator Evaluation Mode (`APEX DS`):** Running **APEX DS** in simulated input mode (`simul`) acts as an uncounted evaluation mode—hardware channel, plot display (`AEROPLOTS`), and optional DS feature flags (`PARAMETER_SERVER`, `RWX_COMPRESSION`, `DS_MANAGER`) are not consumed. Note that pre-release builds (Alpha `14`-day, Beta `60`/`62`-day, RC `21`-day) still enforce build-date expiration checks.
- **Hardware Acquisition (`APEX DS`):** When acquiring from real hardware, the following rules apply:
    - **Counted Channel Pools (`<VENDOR>_CHANNELS` and `ANY_CHANNELS`):** Each active hardware input channel checks out one channel license. DS attempts to allocate from the matching vendor pool first (for example `NI_CHANNELS`, `VTI_CHANNELS`, `GS_CHANNELS`, `MECALC_CHANNELS`, `SCANI_CHANNELS`) and falls back to the generic `ANY_CHANNELS` pool if vendor-specific seats are exhausted. (Legacy FlexNet maps these to `APEXDS_CHANNELS_<vendor>` and `APEXDS_CHANNELS_ANY`.)
    - **Shared Plot Display Token (`AEROPLOTS`):** Opening the full Engineering Plots interface during real hardware acquisition checks out one `AEROPLOTS` license (known as **DR Plot Interface** / `APEXDS_AEROPLOTS` in legacy FlexNet). These seats are pooled across all running **APEX DS** and **APEX DR** instances.
    - **Boolean Feature Flags:** Non-counted feature flags enable or disable DS subsystems globally:
        - **`PARAMETER_SERVER`** *(legacy `PARAMETER`)* — Enables derived/computed parameters and external parameter sources.
        - **`RWX_COMPRESSION`** *(legacy `COMPRESSION`)* — Enables compressed `.rwz` raw data recording.
        - **`DS_MANAGER`** *(legacy `MANAGER`)* — Allows DS to accept remote manager control connections from **APEX DM (`DM-cmd` / `DM-api`)** and **`DSAPI`** tools.
- **Remote Display (`APEX DR`):** **APEX DR** (`DR`) always requires one **`AEROPLOTS`** license on startup, drawn from the same shared pool used by **APEX DS**.
- **Data Manager & `DSAPI` (`DM`, `DSAPI`):** Remote manager automation requires `DS_MANAGER` on non-simulator **DS** targets. Standalone **`DSAPI`** tools check out `APEXAPI_NET_STREAM`, `APEXAPI_NET_RECORD`, and `APEXAPI_NET_CONFIG` (`DM` is registered under application ID `DM`; embedded `DS`/`DX+` clients operate in passthrough mode).
- **Data Viewer (`APEX DV`) & Post-Processing (`APEX DX` / `DX+`):** **APEX DV** (`DV`) can run unlicensed in basic mode, while optional features (`DVFILE`, `DVBANNER`, `DVPROJECT`, `DVSCREEN2`–`DVSCREEN4`) consume `ANALYSIS` tokens (`5` tokens each), shared with **APEX DX**, **GageMap**, and **BT**.
- **Device Drivers:** Individual hardware and processing plugins are not licensed standalone; channel entitlements are enforced by the host **APEX DS** process (with optional hardware serial number entitlements configured in your APEX license file).

---

## Modern Licensing: APEX License Manager (`ApexLM` / `ALM`)

Current and future **APEX DS** releases connect to **[APEX License Manager (`ApexLM`)](../../../License%20Manager/README.md)**.

> [!WARNING]
> **Legacy FLEXlm / `lmgrd` Discontinuation Notice (October 2027)**
>
> The previous licensing method using **FLEXlm / FlexNet Publisher (`lmgrd` license server, `lmtools`, `lmutil`, `.lic` files, and `27000@host`)** will be **discontinued as of October 2027**. All product versions going forward exclusively use **APEX License Manager (`ApexLM`)**.

### Network Ports & Endpoints

| Component | Default Endpoint / Env Var | Purpose |
| :--- | :--- | :--- |
| **Local Workstation Service** | `127.0.0.1:27884` (`APEXLM_HOST` / `APEXLM_PORT`) | Local client connection to **APEX License Manager** (`5000 ms` `APEXLM_TIMEOUT`). DS requires an active local service. |
| **Central Floating Server** | `27885` (`APEXLM_SERVER_PORT`), optional `27886` (`APEXLM_SERVER_LISTEN`) | Incoming connection port for floating `PASSTHROUGH` workstations. |
| **Local Web Administration UI** | **`http://127.0.0.1:27887/`** (`APEXLM_MANAGEMENT_PORT`) | Browser console opened by **Configure** in DS/DR or `ApexLM_Tray`: load an APEX license file, inspect active usage, configure upstream server, and **Reserve** offline seats. |
| **Server Web Administration UI** | `http://127.0.0.1:27888/` (`APEXLM_SERVER_MANAGEMENT_PORT`) | Browser console on dedicated floating license server hosts. |

### Operating Modes

1. **`LOCAL` Mode (Node-Locked):** Your **APEX license file** is installed through the local **APEX License Manager** Web UI (`http://127.0.0.1:27887/`) or CLI and bound to the workstation's **Host ID** (network adapter address).
2. **`PASSTHROUGH` Mode (Floating Client & Offline Reservations):** The local **APEX License Manager** service (`127.0.0.1:27884`) forwards license requests to a central floating server on TCP `27885`/`27886`. Users can reserve entitlements for offline use for up to **30 days** from the **Reserve** tab in **`http://127.0.0.1:27887/`** ([Web UI & Reservations](../../../License%20Manager/web-ui-and-reservations.md)).
3. **`SERVER` Mode (Floating License Server):** Runs the central floating **APEX License Manager** server service. DS/DR workstations do not connect directly to port `27885`; instead they connect to their local `PASSTHROUGH` service on `27884`.

See also: **[Workstation & Server Setup](../../../License%20Manager/setup-and-server.md)** · **[CLI Tools Reference](../../../License%20Manager/cli-reference.md)** · **[Software License Agreement](../../../Release%20Policies/software-license-agreement.md)**

### Hardware Serial Entitlements & Version Ceilings

- APEX license files enforce per-application version ceilings (for example, `"2026.52"`).
- Licenses may authorize hardware acquisition for specific device serial numbers per vendor (`mecalc`, `scanivalve`, `datatel`, `hgl`, `pacific`, `ni`, `dewesoft`, `ps9016`, `vti`, or all units when issued with a wildcard entitlement).

---

## Legacy FlexNet Licensing (`27000@host`) *(Discontinued October 2027)*

Legacy APEX DS builds only used Flexera Software's FlexNet (`lmgrd`) license manager, which is **discontinued as of October 2027**. Plan migration to **[APEX License Manager (`ApexLM`)](../../../License%20Manager/README.md)** before October 2027.

### Node Locked Licensing

The simplest FlexNet method uses a node-locked `.lic` file tied to the computer's FlexNet **Host ID**:

1. Obtain the FlexNet Host ID from the licensing configuration dialog and provide it to APEX, Inc.
2. Copy the returned `.lic` file either to the standard `../licenses` directory relative to the executable or to a custom path specified in the GUI.

Node-locked counts for channels, plot interfaces, or tokens are shared among all local application instances on that host regardless of user account.

### Legacy Activation-Code Licensing

Legacy FlexNet deployments may also use node-locked activation codes instead of `.lic` files, letting users request, activate, return, and transfer entitlements against the APEX activation server (including offline workflows using short alphanumeric code sequences).

### Server Based Licensing

Hosting FlexNet licenses on a central server runs Flexera `lmgrd` (typically **`27000@<host>`**) on a dedicated server machine. Client workstations install no `.lic` files and instead point to the server hostname or IP.

Licenses are allocated first-come, first-served until counts are exhausted and reclaimed when an application exits. Clients running in FlexNet Server mode can also **borrow** licenses for disconnected field operation (for up to one year) and return them early upon reconnecting.
