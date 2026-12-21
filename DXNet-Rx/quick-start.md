# DXNet-Rx Quick Start Guide

Get up and running with **DXNet-Rx** on Windows or Android in under five minutes—either offline with built-in **Demo Mode** or connected to a live **APEX DX+** publisher on your LAN.

---

## 1. Install DXNet-Rx (Free Companion App)

**DXNet-Rx** is free to download and requires **no separate client license** on viewing devices:

- **Windows 10 / 11 (`x64`)**: Install **DXNet-Rx** from the **Microsoft Store** (or via your organization's APEX distribution package).
- **Android (7.0 / API 24+)**: Install **DXNet-Rx** from **Google Play** on your Android phone or tablet.

---

## 2. Option A — Explore Offline with Demo Mode

No acquisition hardware is needed to try every visualization and dashboard control:

1. Launch **DXNet-Rx**.
2. Open the **Stream Channels** (`☰`) sidebar menu if it is collapsed.
3. Toggle the **`Demo Mode`** switch ON at the top of the **Stream Channels** menu.
4. DXNet-Rx starts a built-in simulated turbine publisher and populates a starter multi-widget dashboard with live waveforms, spectra, trends, and limit transitions.

> [!NOTE]
> **Demo Mode** and live publisher connections are **mutually exclusive**. Turn **Demo Mode** OFF before connecting to live LAN sources (`+ Source` and `Connect / Scan LAN` are disabled while Demo Mode is active), and disconnect live sources before enabling Demo Mode.

![DXNet-Rx Demo Mode Live Dashboard](images/dxnetrx-page.png)

---

## 3. Option B — Connect to a Live DX+ Publisher on Your LAN

1. On your DX+ host (`DX+DAQ` or `DX+OnlineAnalysis`), ensure a **DXNet Transmitter** (`DX+ Transmit`) output is enabled and streaming.
2. Ensure your Windows PC or Android device is on the same LAN / Wi-Fi subnet as the DX+ host.
3. In **DXNet-Rx**, click **`+ Source`** in the **Stream Channels** (`☰`) sidebar or **`Connect / Scan LAN`** on the empty workspace welcome card.
4. Discovered publishers appear automatically under **LAN DISCOVERY**.
    - If the publisher displays **`Auth Required`**, clicking Connect automatically expands **`MANUAL CONNECTION (HOST / PORT)`** so you can enter the password in **`Password (Optional)`** and reconnect.
    - Otherwise, click **`Connect`** beside the publisher.
5. *(For routed subnets or VPNs where automatic discovery is blocked)*: Expand **`MANUAL CONNECTION (HOST / PORT)`** (collapsed by default), enter the **Host / IP** and **Control Port** (default `27126`), and click **`Connect Host`**.

---

## 4. Add, Inspect, Organize & Clear Plots

1. **Browse Channels**: Open the **Stream Channels** (`☰`) sidebar (or click **`Browse Streams`** on the welcome card once connected), expand an Origin Group, and optionally expand the collapsible **`Filters`** bar to search, pick an **Origin**, set **`Add As`**, or tap quick filter pills (`All`, `Plot`, `Alert`, `FFT`, `Stats`).
2. **Choose Default Plot Type**: Pick a representation in **Add As** (e.g., `Strip`, `Scope`, `FFT`, `Digital`, `Dial`).
3. **Add a Plot**: Tap any channel row or **`+`**. For multi-variant channels (`Src (N)`), pick the exact source variant (e.g., **Raw**, **Scaled**, **`SERVER FFT`**, or **`ON-DEVICE FFT`**) and click **`Plot New Tile`**.
4. **Inspect Live Data**:
    - Drag horizontally across Cartesian plots (`Strip`, `Scope`, `History`, `FFT`) for a live `(X, Y)` crosshair readout.
    - Double-tap any plot to dismiss the crosshair and reset Spectral Peak Hold & Min/Max stats.
    - Click **`Pause`** in the top bar to freeze redraws while background buffers continue recording, and click **`Resume`** when done.
5. **Manage Pages or Clear the Current Page**:
    - Click **`+ Page`** to organize up to 16 plots per page (background pages stay subscribed automatically). Use the dedicated **Rename Active Page** (pencil) button next to **`+ Page`** to rename the active page at any time.
    - Click **`Clear`** in the top bar to remove plots on the **current page only**—other pages and their subscriptions are preserved.

---

## Next Steps

- Learn about large channel catalogs and variants in **[Connecting & Browsing Streams](connecting-and-streams.md)**.
- Explore all 9 visualizations and tile settings in **[Plots & Multi-Page Dashboards](plots-and-dashboards.md)**.
- Configure limit bands, themes, and LAN firewalls in **[Limits, Themes & Settings](limits-and-settings.md)**.
