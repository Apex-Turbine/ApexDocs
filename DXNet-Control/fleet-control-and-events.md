# Fleet Control, Recording & Events

**DXNet Control** lets a single operator coordinate acquisition, recording, and event tagging across one or multiple **APEX DX+** hosts simultaneously while enforcing deterministic safety gating.

---

## 1. Connecting to DX+ Control Endpoints

Click **`+ Connect System`** in the top navigation bar (or inside the **`☰`** slide-over menu drawer on phones) to open the control connection overlay:

- **LAN Auto-Discovery**: Click **`Scan Control`** to discover all DX+ systems advertising remote control on your local network (see the [Required Network Ports table](telemetry-and-audit-log.md#3-mobile-drawer-themes-persistence-network-ports) for firewall configuration), then click **`Request Control`** beside the host you want to operate.
- **Manual Connection**: Enter a single **`host:port`** (e.g., `192.168.1.50:27100`) and optional **`Alias`** for routed networks or VPNs, then click **`Connect`**.
- **Saved Control Profiles**: Previously connected endpoints appear as reusable **Saved Control Profiles** chips for one-tap reconnection (with **`×`** to remove a saved profile).
- **Host Operator Approval**: When requesting control, DXNet Control sends your **Operator Username** and **Controller Host Label** to the DX+ host. The host displays a confirmation prompt before approving the remote control session. If denied or already controlled by another operator, DXNet Control shows the reason on the system card and records it in the Audit Log.
- **Clean Release**: Clicking **Disconnect** (`×`) on a card—or closing DXNet Control—automatically releases the remote control lock on the DX+ host.

---

## 2. Connected Fleet Cards (`Control` Tab)

![Connected DX+ Fleet Cards in Ready State](images/dxnetcontrol-control.png)

Each connected DX+ host displays an interactive card containing:

- **Target Checkbox**: Includes or excludes the host from **Persistent DAQ Control Dock** fleet commands. Use **`Select All`** and **`Clear`** above the grid (or **`All`** and **`None`** in the dock) to manage multi-host targeting quickly.
- **State & Mode Badges**: Live state (`Ready`, `Starting`, `Running`, `Recording`, `Event Recording`, `Stopping`, `Stopped`, `Error`) and writer mode indicator (e.g., `Event Only`).
- **Approval & Health Strip**: Shows approval status, total pipeline components, and live round-trip latency (`RTT`).
- **Live Writer Telemetry**: Displays the active **Event #**, live **Write Rate (`MB/s`)**, and **Available Storage** progress bar (reflecting the fullest active database drive).
- **Per-Host Controls**: Dedicated **Start/Stop**, **Record/Stop**, **Event/Stop**, and **Next Ev** buttons that act solely on that individual host.
- **Components & Maintenance Row**:
    - **Components**: Expands the list of pipeline components and their individual statuses.
    - **Reconnect (`↻`)** & **Disconnect (`×`)**: Re-establish or release the host connection.
- **Linked DXNet Transmitters**: One-click shortcuts at the bottom of the card open the **`Data`** tab channel picker directly against any DXNet stream publisher hosted by that DX+ system.

Below the fleet card grid, a compact **`RECENT LOG`** strip displays the latest operator audit entries, the active/latest timer summary, and an **`Open Full Log`** shortcut to the **`Log`** tab.

---

## 3. Persistent DAQ Control Dock

The **Persistent DAQ Control Dock** stays pinned directly under the top navigation bar across **`Control`**, **`Data`**, and **`Log`** views:

![Persistent DAQ Control Dock During Active Event Recording](images/dxnetcontrol-recording.png)

| Control | Function | Visibility / Gating |
| :--- | :--- | :--- |
| **Start / Stop** | Starts or stops acquisition across all targeted hosts | Always visible; enabled when at least one targeted host is ready/running |
| **Record / Stop** | Starts or stops continuous database recording | Automatically hidden when targeted hosts have no database writers or run in **Event-Only** mode |
| **Event / Stop** | Starts or stops an event recording segment | Shown whenever database writers are configured |
| **Next** | Advances to the next event number and tags the boundary | Enabled during active event recording |
| **Event # Spinner** | 4-digit event number input with `▲` / `▼` steppers | Shown whenever database writers are configured |
| **Event Flag Editor** | Comma-separated event flag input plus **`+`** metadata shortcut | Shown whenever database writers are configured |

### Status Bar, Live Clock & Inline Quick Metadata
- **Recessed Status & Live Clock / Timers Strip**: Directly below the dock command buttons, a recessed strip shows the aggregate fleet status, a live clock with active acquisition/recording/event timers, and any active fleet writer mode badge (e.g., `Event Only`).
- **Fleet Target Buttons**: **`All`** and **`None`** buttons next to the target summary quickly select or deselect all connected hosts.
- **Inline Quick Metadata & Flag Chips**: Enter a **`Quick event note`**, **`Test Cell / Rig`**, and **`Test ID`** directly in the dock (collapsible on phones), toggle quick flag chips (**`A`**, **`D`**, **`T`**, **`S`**), or click **`Metadata...`** to open the full overlay.

---

## 4. Test Cell Event Metadata & Flags

Open the **Test Cell Event Metadata** overlay from the dock (or from the **`☰`** mobile drawer) to pre-populate metadata attached to event recording commands and audit log entries:

- **Event Number & Quick Flags**: Pick default synchronized test-cell flags (**`A`** Accel, **`D`** Decel, **`T`** Transient, **`S`** Steady State) or add/combine custom comma-separated flags.
- **Test-Cell Context Fields**:
    - **Test Cell / Rig**, **Test Stand**, **Test ID**, **Operator**
    - **Installation**, **Build**, **Article**
    - **Classification**, **Date**, **Test Info**
    - **Operator Notes** and custom **`Key=Value`** pairs (one per line).
- Click **`Apply Metadata`** to store your active defaults (automatically persisted across restarts).
