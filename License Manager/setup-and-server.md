# Workstation Daemon & Floating License Server Setup

This guide details deploying, hardening, operating, and troubleshooting both **APEX License Manager** daemons on Windows and Linux.

> [!NOTE]
> **Two Distinct System Services**
>
> **APEX LM Daemon (`ApexLM_Service`)** and **APEX LM Server Daemon (`ApexLM_Server_Service`)** are separate services with independent TCP ports, environment namespaces, OS service names, and local data directories. A license server host can simultaneously run `ApexLM_Server_Service` (serving floating seats to your organization) and `ApexLM_Service` (serving local APEX applications on that same machine).

---

## 1. Comparison: Workstation Daemon vs. Server Daemon

| Attribute | APEX LM Daemon (`ApexLM_Service`) | APEX LM Server Daemon (`ApexLM_Server_Service`) |
| :--- | :--- | :--- |
| **Supported Modes** | `LOCAL` (node-locked) or `PASSTHROUGH` (forwards to server & caches offline reservations) | **Locked to `SERVER`** (`LOCAL` and `PASSTHROUGH` disabled) |
| **License Requirement** | Standard workstation license (in `LOCAL` mode) or upstream server (in `PASSTHROUGH` mode) | Server-enabled license matching the server host ID |
| **Licensing Bind Address & Port** | `127.0.0.1:27884` (`APEXLM_PORT`) | `27885` (`APEXLM_SERVER_PORT`), optional `27886` (`APEXLM_SERVER_LISTEN`) |
| **Local Admin UI / API** | `http://127.0.0.1:27887/` (`APEXLM_MANAGEMENT_PORT`) | `http://127.0.0.1:27888/` (`APEXLM_SERVER_MANAGEMENT_PORT`) |
| **CLI Tool** | `ApexLM_CLI` (`ApexLM> `) | `ApexLM_Server_CLI` (`ApexLM-Server> `) |
| **Windows Service Name** | `ApexLMService` | `ApexLMServerService` |
| **Linux `systemd` Unit** | `/etc/systemd/system/apexlm.service` | `/etc/systemd/system/apexlm-server.service` |
| **Service Data Directory** | Windows: `C:\ProgramData\APEX\APEXLM\`<br>Linux: `/var/lib/apexlm/` | Windows: `C:\ProgramData\APEX\APEXLM_Server\`<br>Linux: `/var/lib/apexlm-server/` |

---

## 2. Operating Modes & Connection Rules

```mermaid
flowchart LR
    subgraph ClientA["Workstation A (LOCAL Mode)"]
        A1["APEX Apps / APIs"] -->|"Local 127.0.0.1:27884"| D1["ApexLM_Service (LOCAL)"]
        D1 -->|"Validates License & Host ID"| DB1[("Local License Store")]
    end

    subgraph ClientB["Workstation B (PASSTHROUGH Mode)"]
        A2["APEX Apps / APIs"] -->|"Local 127.0.0.1:27884"| D2["ApexLM_Service (PASSTHROUGH)"]
        D2 -->|"Fallback when offline"| GRANT[("Offline Reservations (Up to 30 Days)")]
    end

    subgraph Central["Central License Server (SERVER Mode)"]
        SRV["ApexLM_Server_Service (:27885 / :27886)<br/>Direct remote app connections REJECTED"]
        POOL[("Shared Floating Pool & Reservations")]
        SRV --- POOL
    end

    D2 <-->|"Floating Server Link (<server>:27885)"| SRV
```

- **Why Client Applications Never Target Port `27885` Directly**: `ApexLM_Server_Service` explicitly rejects direct remote checkouts from ordinary client applications with *"App connections in SERVER mode must be made through a local License Manager Service."* Always run a local **APEX LM Daemon** in `PASSTHROUGH` mode on every client workstation so heartbeats, seat reconciliation, proxy settings, and offline reservations operate transparently on `127.0.0.1:27884`.
- **Same-Machine Dual Deployment**: When engineering applications run directly on the license server host, configure the local `ApexLM_Service` in `PASSTHROUGH` mode pointing to `PT_HOST = 127.0.0.1` and `PT_PORT = 27885`.

---

## 3. Windows Service Setup

Installing or managing Windows system services requires an **elevated (Administrator)** PowerShell or Command Prompt.

### Workstation Daemon (`ApexLMService`)

```powershell
# Install native Windows service (auto-start at boot) and start it
ApexLM_Service.exe --install-service
ApexLM_Service.exe --start-service

# Check status, restart, stop, or remove
ApexLM_Service.exe --service-status
ApexLM_Service.exe --restart-service
ApexLM_Service.exe --stop-service
ApexLM_Service.exe --uninstall-service
```

*(Equivalent lifecycle commands are also available inside an elevated `ApexLM_CLI.exe` prompt via `service install`, `service start`, `service stop`, `service restart`, `service status`, and `service uninstall`, or via standard Windows `sc.exe` against `ApexLMService`.)*

### Floating Server Daemon (`ApexLMServerService`)

```powershell
# 1. Validate & stage a server-enabled license
ApexLM_Server_Service.exe install-license "C:\Licenses\server-license.json"

# 2. Install & start the Windows Server Service
ApexLM_Server_Service.exe install
ApexLM_Server_Service.exe start-service

# 3. Verify running status and license validation
ApexLM_Server_Service.exe service-status
ApexLM_Server_Service.exe status
```

---

## 4. Linux `systemd` Service Setup & Hardening

There are no static `.service` files to copy manually; running the installer command as `root` generates hardened **`systemd`** unit definitions automatically, creates the `/var/lib/...` state directory, reloads `systemd`, and enables boot autostart.

### Installing & Managing Daemons on Linux

```bash
# Install workstation daemon -> /etc/systemd/system/apexlm.service (StateDirectory: /var/lib/apexlm)
sudo ./ApexLM_Service --install-service
sudo ./ApexLM_Service --start-service
sudo ./ApexLM_Service --service-status

# Install central floating server daemon -> /etc/systemd/system/apexlm-server.service (StateDirectory: /var/lib/apexlm-server)
sudo ./ApexLM_Server_Service install-license /etc/apexlm/server-license.json
sudo ./ApexLM_Server_Service install
sudo ./ApexLM_Server_Service start-service
sudo ./ApexLM_Server_Service service-status
```

### Generated `systemd` Hardening & Diagnostics

- **Environment & Storage**: Generated units persist system-wide license state under `/var/lib/apexlm/` (or `/var/lib/apexlm-server/`) across reboots and headless 24/7 operation.
- **Kernel/FS Sandboxing**: Units enable `NoNewPrivileges=true`, `PrivateTmp=true`, `ProtectSystem=strict`, `ProtectHome=true`, `ReadWritePaths=<state_dir>`, `ProtectKernelTunables=true`, `ProtectKernelModules=true`, `ProtectControlGroups=true`, `RestrictRealtime=true`, and `LockPersonality=true`.
- **Inspecting Service Logs**:
    ```bash
    sudo systemctl status apexlm apexlm-server
    sudo journalctl -u apexlm -u apexlm-server -f
    ```

---

## 5. Server License Validation, Hot-Reload & Security Behavior

### Startup Validation (`SERVER` Mode)

Before `ApexLM_Server_Service` starts:

1. It validates the structure and integrity of the installed license file.
2. It verifies that the license is authorized for floating license server (`SERVER`) use *(workstation-only licenses are rejected)*.
3. It verifies that the server machine matches the licensed Host ID.

### Safe Live License Changeover (Hot-Reload)

You can install an updated or expanded license through **`http://127.0.0.1:27888/#config`**, **`ApexLM_CLI loadlic`**, or **`ApexLM_Server_CLI loadlic`** without restarting the service:

- **Zero Active Checkouts**: The new license is validated atomically, persisted in local service storage, reconciled with any active offline reservations, and activated immediately.
- **Active Checkouts Present on Server**: If **any** features, token seats, or hardware licenses are currently checked out by connected clients, the server **safely rejects the live changeover** and reports a summary of the active checkouts so running test acquisitions are never invalidated mid-run. Have clients exit or check in seats before applying the replacement server license.
- **Atomic Rollback**: If a replacement license fails validation or host checks, the service logs an audit entry and rolls back cleanly to the previously valid license.

---

## 6. Heartbeats, Session Reaper, Endpoint Security & Crash Dumps

- **Heartbeat & Stale-Session Reaper (`120 s`)**: Connected applications send periodic keepalive heartbeats (every `30 s` in standard SDKs / `5 s` in DX+ desktop applications). Any client connection showing no activity for **120 seconds** is automatically evicted by the server reaper, reclaiming its checked-out seats back into the shared pool.
- **Instance-Aware Non-Accrual Deduplication**: Non-accrual features checked out multiple times within the same registered application `instance_id` are deduplicated using `max(existing, requested)` so multi-module applications never consume duplicate seats.
- **Single-Instance Guard**: Only one instance of `ApexLM_Service` (or `ApexLM_Server_Service`) can run per variant at a time; launching a duplicate prints the active process ID and username and exits.
- **Loopback State Protection (`management.endpoint`)**: When a service starts, it writes its bound local HTTP management URL to `management.endpoint` inside its data directory, restricts file permissions (`icacls` on Windows to SYSTEM, Administrators, and owner; `0600` on Linux), and removes the file on clean shutdown. If the configured HTTP port is already in use, it automatically binds a free ephemeral port and advertises that live URL via `management.endpoint`.
- **Crash Diagnostic Dumps (`apexlm.crash.dmp`)**: Unhandled fatal daemon exceptions automatically write a diagnostic dump file (`apexlm.crash.dmp`) in the service data directory, inspectable from either the **Log** tab of the Web Admin UI or `ApexLM_CLI crash-dump` even while the service is stopped.

> [!WARNING]
> **Deprecation Timeline for `lmgrd`**
>
> All legacy FlexNet Publisher (`lmgrd`, `27000@host`) server workflows will be retired in **October 2027**. New test cells and server hosts should standardize directly on **APEX LM Server Daemon** (`ApexLM_Server_Service`) and workstation `PASSTHROUGH` daemons.

See also: [CLI Tools Reference](cli-reference.md) · [Web Admin UI, Configuration & Reservations](web-ui-and-reservations.md) · [Release Policies & System Requirements](../Release%20Policies/system-requirements.md)
