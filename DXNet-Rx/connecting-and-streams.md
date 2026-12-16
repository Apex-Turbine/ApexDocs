# Connecting & Browsing Streams

**DXNet-Rx** can connect to multiple **APEX DX+** publishers simultaneously and collapse thousands of multi-stage streams into a fast, searchable channel browser.

---

## 1. Connecting to DXNet Publishers

Open the **DXNet Publisher Connections** overlay via **`Connect`** in the top bar, **`+ Source`** in the Stream Channels panel, or **`Connect / Scan LAN`** on the empty workspace card.

### LAN Auto-Discovery (mDNS — `_dxnet._tcp.local`)
1. Click **`Scan LAN`** (also triggered automatically when opening the connections dialog with no listed servers).
2. DXNet-Rx probes `_dxnet._tcp.local` over UDP multicast `224.0.0.251:5353` across active Ethernet and Wi-Fi interfaces.
3. Each discovered server displays its **name**, **best reachable IP and control port**, **transport (`tcp` or `ws`)**, and **`Open`** / **`Auth Required`** badge.
4. If authentication is enabled on the transmitter, enter the password in **Password (Optional)** before clicking **`Connect`**. *(Passwords are used in memory for the session and are never written to disk.)*
5. When a host advertises multiple IP addresses, DXNet-Rx automatically ranks same-subnet physical interfaces first and falls back across candidate IPs if needed.

### Manual Connection (`tcp://` or `ws://`)
Use manual connections across routed subnets, VPNs, or port-forwarded links:

1. Enter **Host / IP** and **Control Port** (default `27126`).
2. Optionally set a friendly **Alias**, enter a **Password**, or enable **Use WebSocket (`ws://`)**.
3. Click **`Connect Host`**. Saved manual connections (host, port, alias, transport) reconnect automatically on subsequent app launches.

### Monitoring & Disconnecting Active Sessions
Active connections appear at the bottom of the connections modal with:

- Live **status indicator** (connected / reconnecting),
- **Channel count**,
- Live **packet rate (`msg/s`)** and **bandwidth (`KB/s` or `MB/s`)**.

If a DX+ publisher restarts on a new streaming port, DXNet-Rx automatically re-queries `PUB_INFO` and re-subscribes active plots. Click the **Disconnect** icon beside any session to close it and release its stream subscriptions.

---

## 2. Origin-Collapsed Stream Browser

When a DX+ pipeline publishes raw sensor channels, engineering-unit scaled signals, server-computed FFT spectra, `Statistics`, and `Modal Limits` derived from the same physical sensor, DXNet-Rx collapses all variants under a single shared **Origin Source** group and channel name:

![DXNet-Rx Origin-Collapsed Stream Channels Browser](images/dxnetrx-page.png)

- **Expand / Collapse**: Tap an Origin Group header or nested container node (for example, `Statistics -> Max / Min / Avg / Peak / P2P / RMS` or `Modal Limits -> 1X Synchronous -> Limit Percent / Peak Amplitude / Peak Frequency`), or use the header **Expand All** / **Collapse All** buttons.
- **Search Box**: Filter instantaneously by origin name, channel name, processor stage, or engineering unit.
- **Origin Picker**: Scope the tree to a single Origin Source (`All Origins` by default).
- **Add As Picker**: Choose the default plot or gauge type created when tapping a channel.

### Quick Filter Pills
| Filter | Behavior |
| :--- | :--- |
| **`All`** | Displays all plottable channels and nested containers |
| **`Plot`** | Displays only channels currently plotted on any dashboard page |
| **`Alert`** | Displays only channels currently in `WARN` or `ALERT` state |
| **`FFT`** | Displays channels publishing a streamed complex spectrum (`C32` / `C64`) |
| **`Stats`** | Displays nested `Statistics` and `Modal Limits` container channels |

---

## 3. Data Source Selector (`Src (N)`)

- **Single-variant channels**: Tap the row or **`+`** to plot immediately using your selected **Add As** type.
- **Multi-variant channels (`Src (N)` badge)**: Tap the row, **`+`**, or **`Src (N)`** to open **Select Plot & Data Source**:
    1. Select the desired **Plot Representation**.
    2. Pick the exact source variant—such as **Raw (`V`)**, **Scaled (`mil` / `g`)**, **`SERVER FFT`**, or **`ON-DEVICE FFT`** (when computing an FFT locally on a time-domain waveform; an amber notice clearly indicates local FFT computation).
    3. Click **`Plot New Tile`**.
