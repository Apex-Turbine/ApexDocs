# Connecting & Browsing Streams

**DXNet-Rx** can connect to multiple **APEX DX+** publishers simultaneously and collapse thousands of multi-stage streams into a fast, searchable channel browser.

---

## 1. Connecting to DXNet Publishers

Open the **DXNet Publisher Connections** overlay via **`+ Source`** in the **Stream Channels** (`☰`) sidebar or **`Connect / Scan LAN`** on the empty workspace welcome card. *(Once connected, **`Browse Streams`** also appears on the welcome card to open the Stream Channels sidebar directly.)*

> [!NOTE]
> Live source buttons (**`+ Source`** and **`Connect / Scan LAN`**) are disabled while **`Demo Mode`** is toggled ON. Turn off the **`Demo Mode`** switch at the top of the **Stream Channels** menu before connecting to live publishers.

### LAN Auto-Discovery
1. Click **`Scan LAN`** (also triggered automatically when opening the connections dialog with no listed servers).
2. DXNet-Rx automatically probes your active Ethernet and Wi-Fi interfaces for **APEX DX+** publishers on the local subnet (see the [Network, Wi-Fi & Firewall Checklist](limits-and-settings.md#3-network-wi-fi-firewall-checklist) for required firewall ports).
3. Each discovered server displays its **name**, **best reachable IP and control port**, **transport (`tcp` or `ws`)**, and **`Open`** / **`Auth Required`** badge.
4. If authentication is enabled on the transmitter (`Auth Required`), DXNet-Rx automatically expands **`MANUAL CONNECTION (HOST / PORT)`** when needed so you can enter the password in **`Password (Optional)`** before connecting. *(Passwords are used in memory for the session and are never written to disk.)*
5. When a host advertises multiple IP addresses, DXNet-Rx automatically ranks same-subnet physical interfaces first and falls back across candidate IPs if needed.

### Manual Connection (`tcp://` or `ws://`)
The **`MANUAL CONNECTION (HOST / PORT)`** section starts collapsed to keep LAN discovery front and center. Tap its header to expand it for routed subnets, VPNs, port-forwarded links, or entering an authentication password:

1. Enter **Host / IP** and **Control Port** (default `27126`).
2. Optionally set a friendly **Alias**, enter a **Password**, or enable **Use WebSocket (`ws://`)**.
3. Click **`Connect Host`**. Saved manual connections (host, port, alias, transport) reconnect automatically on subsequent app launches.

### Monitoring & Disconnecting Active Sessions
Active connections appear at the bottom of the connections modal with:

- Live **status indicator** (connected / reconnecting),
- **Channel count**,
- Live **packet rate (`msg/s`)** and **bandwidth (`KB/s` or `MB/s`)**.

If a DX+ publisher restarts on a new streaming port, DXNet-Rx automatically refreshes publisher stream metadata and re-subscribes active plots. Click the **Disconnect** icon beside any session to close it and release its stream subscriptions.

---

## 2. Origin-Collapsed Stream Browser

When a DX+ pipeline publishes raw sensor channels, engineering-unit scaled signals, server-computed FFT spectra, `Statistics`, and `Modal Limits` derived from the same physical sensor, DXNet-Rx collapses all variants under a single shared **Origin Source** group and channel name:

![DXNet-Rx Origin-Collapsed Stream Channels Browser](images/dxnetrx-page.png)

- **Expand / Collapse**: Tap an Origin Group header or nested container node (for example, `Statistics -> Max / Min / Avg / Peak / P2P / RMS` or `Modal Limits -> 1X Synchronous -> Limit Percent / Peak Amplitude / Peak Frequency`), or use the header **Expand All** / **Collapse All** buttons.
- **Collapsible `Filters` Bar**: Tap **`Filters`** (shows **`Filters (Active)`** with an accent border when a filter is applied while collapsed) to reveal or hide:
    - **Search Box**: Filter instantaneously by origin name, channel name, processor stage, or engineering unit.
    - **Origin Picker**: Scope the tree to a single Origin Source (`All Origins` by default).
    - **Add As Picker**: Choose the default plot or gauge type created when tapping a channel.
    - **Quick Filter Pills**:

| Filter | Behavior |
| :--- | :--- |
| **`All`** | Displays all plottable channels and nested containers |
| **`Plot`** | Displays only channels currently plotted on any dashboard page |
| **`Alert`** | Displays only channels currently in `WARN` or `ALERT` state |
| **`FFT`** | Displays channels publishing a streamed complex spectrum |
| **`Stats`** | Displays nested `Statistics` and `Modal Limits` container channels |

---

## 3. Data Source Selector (`Src (N)`)

- **Single-variant channels**: Tap the row or **`+`** to plot immediately using your selected **Add As** type.
- **Multi-variant channels (`Src (N)` badge)**: Tap the row, **`+`**, or **`Src (N)`** to open **Select Plot & Data Source**:
    1. Select the desired **Plot Representation**.
    2. Pick the exact source variant—such as **Raw (`V`)**, **Scaled (`mil` / `g`)**, **`SERVER FFT`**, or **`ON-DEVICE FFT`** (when computing an FFT locally on a time-domain waveform; an amber notice clearly indicates local FFT computation).
    3. Click **`Plot New Tile`**.
