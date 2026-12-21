# APEX License Manager (`ApexLM`)

**APEX License Manager (`ApexLM`)** is the unified licensing platform and administration toolset for **APEX** desktop applications, acquisition services, industrial bridges, and custom developer SDKs across **Windows** and **Linux**.

> [!WARNING]
> **Legacy FLEXlm / `lmgrd` Discontinuation Notice (Effective October 2027)**
>
> The legacy licensing mechanism based on **FLEXlm / FlexNet Publisher (`lmgrd` license server, `lmtools`, `lmutil`, legacy `.lic` files, and `27000@host`)** will be **permanently discontinued as of October 2027**. All **APEX** product versions going forward use the modern **APEX License Manager (`ApexLM`)** platform (**APEX LM Daemon**, **APEX LM Server Daemon**, embedded Web Admin UI, and `ApexLM_CLI` / `ApexLM_Server_CLI`). Legacy FlexNet licenses do not convert in place—request updated **ApexLM** licenses through the **[APEX User Portal](https://users.apexturbine.com/)** and plan migrations ahead of October 2027.

---

## Obtaining a License & Licensing Options

APEX enterprise software suites (`DS`, `DX`, `GageMap`, `DX+`) and developer SDKs (`DS-API`, `Phoenix API`) are licensed through quote-based agreements tailored to your organization's engineering and test-cell workflows. *(Companion apps **DXNet-Rx** and **DXNet Control** are free on the Microsoft Store and Google Play and require **no separate client license**.)*

### Licensing Options

| Option | Options Available | How It Works |
| :--- | :--- | :--- |
| **Deployment Type** | **Node-Locked (`LOCAL`)** or **Floating Network (`SERVER` + `PASSTHROUGH`)** | Node-locked licenses bind directly to a single workstation. Floating network licenses host a shared pool on a central license server for teams across your LAN/VPN, including **offline reservations for up to 30 days**. |
| **License Term** | **Perpetual** or **Term** | Perpetual licenses never expire for software versions within their covered maintenance ceiling; term licenses remain active through the contracted end date. Every new purchase includes **1 year of Software Maintenance**. |
| **Feature Counts** | **Counted**, **Uncounted (Unlimited)**, **Included**, **Accrual** | Fixed seat counts, unlimited entitlements, bundled zero-cost features, and accrual features (where repeated requests from one application accumulate, vs. non-accrual deduplication per running instance). |
| **Shared Token Pools** | Shared credit pools (e.g., `ANALYSIS`) | One shared balance consumed across governed analysis capabilities according to each feature's published token cost. |
| **Hardware Entitlements** | **Hardware Serial** or **Counted Hardware Pools** | Authorizes physical acquisition chassis and devices by vendor (`mecalc`, `ni`, `vti`, `scanivalve`, `datatel`, `pacific`, `hgl`, `dewesoft`, `ps9016`, etc.) using approved serial numbers or pool counts. |

### How to Request & Activate a License

1. Install **APEX License Manager (`ApexLM`)** on the target workstation (for `LOCAL` mode) or central license server (for `SERVER` mode).
2. Open the local Web Admin UI (`http://127.0.0.1:27887/` on a workstation or `http://127.0.0.1:27888/` on a server).
3. On the **Overview** tab in the **Host** card, click **Download license request** to save `license-request.json` containing your machine's Host ID.
4. Submit `license-request.json` through the **[APEX User Portal](https://users.apexturbine.com/)** or contact APEX via **[https://apexturbine.com/](https://apexturbine.com/)** to receive your license file.
5. Install the issued license file via the **Configuration** tab of the Web Admin UI or using `ApexLM_CLI` / `ApexLM_Server_Service`.

### Migrating from Legacy FlexNet (`lmgrd`)

- Legacy FlexNet `.lic` files cannot be reused directly in **ApexLM**.
- Before **October 2027**, generate `license-request.json` from your new **ApexLM** workstation or server host, submit it via the **[APEX User Portal](https://users.apexturbine.com/)**, and transition test cells onto **APEX LM Server Daemon** (`ApexLM_Server_Service`) with workstation `PASSTHROUGH` services.

---

## Architecture Overview

`ApexLM` separates local application licensing traffic from administrative controls (**local-only Web Admin UI and CLI**).

```mermaid
flowchart LR
    subgraph Workstation["Workstation or Acquisition Host"]
        APP["APEX Apps & SDKs<br/>(DS, DX, GageMap, DX+, APIs)"]
        DAEMON["APEX LM Daemon<br/>(ApexLM_Service / :27884)<br/>Modes: LOCAL or PASSTHROUGH"]
        UI["Embedded Web Admin UI<br/>(http://127.0.0.1:27887/)<br/>Opened via ApexLM_Tray or Browser"]
        CLI["Workstation CLI<br/>(ApexLM_CLI)"]
        GRANT["Offline Reservations<br/>(Up to 30 Days)"]
    end

    subgraph ServerHost["Central License Server Host"]
        SRV["APEX LM Server Daemon<br/>(ApexLM_Server_Service / :27885)<br/>Locked to SERVER Mode"]
        SRV_UI["Server Web Admin UI<br/>(http://127.0.0.1:27888/)"]
        SRV_CLI["Server CLI<br/>(ApexLM_Server_CLI)"]
        LEASE["Shared Floating Pool<br/>& Active Reservations"]
    end

    APP <-->|"Local Licensing (127.0.0.1:27884)"| DAEMON
    UI <-->|"Local Management UI"| DAEMON
    CLI <-->|"Local CLI Management"| DAEMON
    DAEMON --- GRANT
    DAEMON <-->|"Floating Server Link (:27885 / :27886)"| SRV
    SRV_UI <-->|"Local Management UI"| SRV
    SRV_CLI <-->|"Local CLI Management"| SRV
    SRV --- LEASE
```

### Key Capabilities

- **Two-Tier Network Architecture**: Client applications connect strictly to the local **APEX LM Daemon** on `127.0.0.1:27884`. In network deployments, only workstation services communicate across the LAN/VPN with the central **APEX LM Server Daemon** (`SERVER` mode rejects direct remote application connections).
- **Tamper-Resistant Host-Bound Licenses**: Issued licenses are validated against the authorized host machine and protected against unauthorized modification.
- **Flexible License Models**: Supports **Node-Locked (`LOCAL`)**, **Floating Network (`SERVER` / `PASSTHROUGH`)**, **Counted**, **Uncounted (Unlimited)**, **Included**, **Accrual**, **Shared Token Pools** (`ANALYSIS` pool with per-feature costs), and **Hardware Serial / Counted Hardware Pools**.
- **Durable Offline Reservations**: Engineers in `PASSTHROUGH` mode can reserve counted features, token pools, and hardware entitlements for disconnected field use for up to **30 days**, with automatic offline failover and pool reservation tracking.
- **Version Ceiling & Session Reaper**: Validates client `YYYY.MM` versions against the installed license and automatically reclaims orphaned seats if an application becomes inactive for more than **120 seconds**.

---

## Shipped Packages & Executables

`ApexLM` is distributed through official **APEX** channels in two deployment packages tailored for workstations and central license servers:

| Package | Executable (`Windows` / `Linux`) | Service Name / `systemd` Unit | Role |
| :--- | :--- | :--- | :--- |
| **Standard Workstation** | `ApexLM_Service.exe` / `ApexLM_Service` | `ApexLMService` / `apexlm.service` | **APEX LM Daemon**: serves local `127.0.0.1:27884` application checkouts (`LOCAL` or `PASSTHROUGH`) and hosts the local Web Admin UI on port `27887`. |
| **Standard Workstation** | `ApexLM_Tray.exe` / `ApexLM_Tray` | *Desktop user process* | System tray status indicator and one-click launcher for the Web Admin UI (**Open Configuration** / **Start Service** / **Restart Service**). |
| **Standard Workstation** | `ApexLM_CLI.exe` / `ApexLM_CLI` | *Administrative CLI* | Interactive and one-shot management shell for workstation services and Windows/`systemd` service lifecycle commands. |
| **Floating Server** | `ApexLM_Server_Service.exe` / `ApexLM_Server_Service` | `ApexLMServerService` / `apexlm-server.service` | **APEX LM Server Daemon**: headless floating license server locked strictly to `SERVER` mode on port `27885` with local Web Admin UI on port `27888`. |
| **Floating Server** | `ApexLM_Server_CLI.exe` / `ApexLM_Server_CLI` | *Administrative CLI* | Interactive and one-shot management shell dedicated to `ApexLM_Server_Service`. |

> [!NOTE]
> Both **APEX LM Daemon** and **APEX LM Server Daemon** use independent ports, environment variables, OS service names, and local data directories, so both can be installed and operated side-by-side on the same host (for example, a license server that also runs local APEX engineering software).

---

## Network Ports, Environment Variables & State Paths

Ports and discovery parameters can be configured via OS environment variables or a local `.env` / `.env.apexlm` file in the service directory:

| Component / Setting | Environment Variable | Default Value | Scope |
| :--- | :--- | :--- | :--- |
| **Standard Daemon Licensing** | `APEXLM_PORT` | `27884` | TCP on `127.0.0.1` (`APEXLM_HOST` overrides client target host). |
| **Server Daemon Licensing** | `APEXLM_SERVER_PORT` | `27885` | TCP listening for `PASSTHROUGH` workstation services. |
| **Server External Listen** | `APEXLM_SERVER_LISTEN` | `27886` | Optional external server listen port. |
| **Standard Web Admin UI / API** | `APEXLM_MANAGEMENT_PORT` (`APEXLM_ADMIN_PORT`) | `27887` | Local-only HTTP (`http://127.0.0.1:27887/`) discovered via `management.endpoint`. |
| **Server Web Admin UI / API** | `APEXLM_SERVER_MANAGEMENT_PORT` (`APEXLM_SERVER_ADMIN_PORT`) | `27888` | Local-only HTTP (`http://127.0.0.1:27888/`) discovered via `management.endpoint`. |
| **Client Request Timeout** | `APEXLM_TIMEOUT` | `5000` | Client request timeout in milliseconds. |

### Local Service Data Directories

Configuration, active license records, reservations, and audit history are persisted locally in the service data directory:

| Daemon | Operating System | Primary System Path (Service) | User-Mode Fallback Path |
| :--- | :--- | :--- | :--- |
| **APEX LM Daemon** | Windows | `C:\ProgramData\APEX\APEXLM\` | `%APPDATA%\APEX\APEXLM\` |
| **APEX LM Daemon** | Linux | `/var/lib/apexlm/` | `~/.local/share/apexlm/` |
| **APEX LM Server Daemon** | Windows | `C:\ProgramData\APEX\APEXLM_Server\` | `%APPDATA%\APEX\APEXLM_Server\` |
| **APEX LM Server Daemon** | Linux | `/var/lib/apexlm-server/` | `~/.local/share/apexlm-server/` |

---

## License Entitlement Rules

All `ApexLM` deployments use current **APEX License Manager** license files issued specifically for your host or license server. Older legacy license formats and FlexNet `.lic` files are rejected without fallback.

- **Host Binding**: Licenses bind to the authorized machine's Host ID (MAC address), or evaluation identifiers for temporary demo licenses. Export your host fingerprint from the Web Admin UI (**Download license request** -> `license-request.json`) when ordering a license from **APEX**.
- **Server-Authorized Licenses**: Central floating license servers (`ApexLM_Server_Service`) require a server-enabled license file issued for that host. Installing a workstation-only license onto a server daemon is rejected.
- **Version Ceilings**: Each licensed application includes a maximum `YYYY.MM` version ceiling. Running a newer software build than covered by your license requires renewing Software Maintenance (see [Software Release Policies & 18-Month Lifecycle](../Release%20Policies/README.md)).
- **Feature Accounting Types**:
    - **Counted**: Fixed seat pool decremented while checked out.
    - **Uncounted (Unlimited)**: Unlimited usage within the licensed host or network.
    - **Included**: Automatically granted locally without consuming floating seats.
    - **Accrual**: Repeated checkouts from the same process accumulate counts (for example, `10` + `20` hardware channels), whereas non-accrual features deduplicate per process instance using the highest requested count.
    - **Token Pools**: Shared credit balance (such as the `ANALYSIS` pool) consumed according to each governed feature's token cost and accrual policy.
- **Hardware Entitlements**: Authorizes physical acquisition chassis and devices by vendor (`mecalc`, `ni`, `vti`, `scanivalve`, `datatel`, `pacific`, `hgl`, `dewesoft`, `ps9016`, etc.) using permitted serial numbers or counted hardware pools.

---

## Documentation Guides

- **[Quick Start Guide](quick-start.md)** — Fast workstation (`LOCAL`) activation and floating (`SERVER` + `PASSTHROUGH`) setup workflows.
- **[Workstation Daemon & Floating License Server Setup](setup-and-server.md)** — Installing Windows/`systemd` services, configuring modes, hot-reloading server licenses safely, heartbeats, and crash diagnostics.
- **[CLI Tools Reference](cli-reference.md)** — Complete command reference for `ApexLM_CLI`, `ApexLM_Server_CLI`, `ApexLM_Service`, `ApexLM_Server_Service`, and `ApexLM_Tray`.
- **[Web Admin UI, Configuration & Reservation System](web-ui-and-reservations.md)** — Detailed guide to every Web UI tab, configuration settings, online license requests, and the 30-day offline **Reserve** system.
- **[Software Release Policies & End-User SLA](../Release%20Policies/README.md)** — Official distribution, 18-month maintenance rule, `AVX2` hardware requirements, support SLA, and API/format commercial restrictions.
