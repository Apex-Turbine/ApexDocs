# DXNet-Rx Quick Start Guide

Get up and running with **DXNet-Rx** on Windows or Android in under five minutes—either offline with the built-in **Demo Rig** or connected to a live **APEX DX+** publisher on your LAN.

---

## 1. Install DXNet-Rx

- **Windows 10 / 11 (`x64`)**: Install **DXNet-Rx** from the Microsoft Store (or via your organization's APEX distribution package).
- **Android (7.0 / API 24+)**: Install **DXNet-Rx** from Google Play on your Android phone or tablet.

---

## 2. Option A — Explore Offline with the Built-In Demo Rig

No acquisition hardware is needed to try every visualization and dashboard control:

1. Launch **DXNet-Rx**.
2. Click **`Launch Demo`** on the welcome card (or open **`Connect`** in the top bar and click **`Launch Demo`**, or click **`Demo`** at the bottom of the Stream Channels panel).
3. DXNet-Rx starts an in-process simulated turbine publisher and populates a starter multi-widget dashboard with live waveforms, spectra, trends, and limit transitions.

![DXNet-Rx Demo Rig Live Dashboard](images/dxnetrx-page.png)

---

## 3. Option B — Connect to a Live DX+ Publisher on Your LAN

1. On your DX+ host (`DX+DAQ` or `DX+OnlineAnalysis`), ensure a **DXPNet Transmitter** (`DX+ Transmit`) output is enabled and streaming.
2. Ensure your Windows PC or Android device is on the same LAN / Wi-Fi subnet as the DX+ host.
3. In **DXNet-Rx**, click **`Connect`** in the top bar (or **`Connect / Scan LAN`** on the welcome card).
4. Discovered publishers appear automatically under **LAN DISCOVERY (`_dxnet._tcp.local`)**.
    - If the publisher displays **`Auth Required`**, enter the password in **Password (Optional)** first.
    - Click **`Connect`** beside the publisher.
5. *(For routed subnets or VPNs where multicast mDNS is blocked)*: Enter the **Host / IP** and **Control Port** (default `27126`) manually and click **`Connect Host`**.

---

## 4. Add, Inspect, Organize & Clear Plots

1. **Browse Channels**: Expand an Origin Group in the left **Stream Channels** panel (tap the sidebar toggle icon on phones).
2. **Choose Default Plot Type**: Pick a representation in **Add As** (e.g., `Strip`, `Scope`, `FFT`, `Digital`, `Dial`).
3. **Add a Plot**: Tap any channel row or **`+`**. For multi-variant channels (`Src (N)`), pick the exact source variant (e.g., **Raw**, **Scaled**, **`SERVER FFT`**, or **`ON-DEVICE FFT`**) and click **`Plot New Tile`**.
4. **Inspect Live Data**:
    - Drag horizontally across Cartesian plots (`Strip`, `Scope`, `History`, `FFT`) for a live `(X, Y)` crosshair readout.
    - Double-tap any plot to dismiss the crosshair and reset Spectral Peak Hold & Min/Max stats.
    - Click **`Pause`** in the top bar to freeze redraws while background buffers continue recording, and click **`Resume`** when done.
5. **Switch Pages or Clear All Plots**:
    - Click **`+ Page`** to organize up to 16 plots per page (background pages stay subscribed automatically).
    - Click **`Clear`** in the top bar to remove all currently added plots across all pages and release their subscriptions cleanly.

---

## Next Steps

- Learn about large channel catalogs and variants in **[Connecting & Browsing Streams](connecting-and-streams.md)**.
- Explore all 9 visualizations and tile settings in **[Plots & Multi-Page Dashboards](plots-and-dashboards.md)**.
- Configure limit bands, themes, and LAN firewalls in **[Limits, Themes & Settings](limits-and-settings.md)**.
