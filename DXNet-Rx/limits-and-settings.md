# Limits, Themes & Settings

---

## 1. Global Limits Monitoring & Limits Inspector

**DXNet-Rx** automatically monitors channel and modal limits published by **APEX DX+** systems:

![DXNet-Rx Global Limits Cache Inspector Modal](images/dxnetrx-limits.png)

- **Automatic Subscription**: Connects to `aggregate_limit_status` and `modal_limit_status` publisher streams, reads per-packet 2-byte limit header flags, and evaluates configured stream range limits (`min`, `max`, `warn`, `alert`).
- **Color Coding**:
    - **Green (`OK` / `GOOD`)**: Within nominal bounds.
    - **Amber (`WARN`)**: Warning threshold exceeded.
    - **Red (`ALERT`)**: Critical alert threshold exceeded.
- **Where Limits Appear**:
    - Top-bar **Global Limits Summary Pill** (`LIMITS: OK`, `WARN (N ch)`, `ALERT (N ch)`),
    - Left status bars in the **Stream Channels** browser,
    - Plot tile borders and dashed threshold bands / gauge arc zones.
- **3-Second Peak-Hold Decay**: Transient `WARN` and `ALERT` spikes hold visibly for **3,000 ms** before decaying back to nominal so brief excursions are never missed.
- **Limits Inspector**: Click or tap the top-bar **Global Limits Summary Pill** at any time to inspect a live breakdown of every warned or alerted channel (`RangeState`, `ModalState`, `OverallState`, and active `Modes`).

---

## 2. Visual Themes & Workspace Persistence

### Built-In Themes
Click the theme button in the top-right bar to cycle between **5 built-in palettes**:

1. **`DX+ Dark`** *(default)*
2. **`Midnight OLED`**
3. **`Slate`**
4. **`DX+ Blue`**
5. **`Engineer Light`**

### Automatic Workspace Persistence
DXNet-Rx automatically saves your dashboard configuration across restarts (`dxnet-rx-workspace.json` in local application data):

- Active theme,
- Dashboard pages, custom page names, and layout presets,
- Tile configurations (plot types, streams, strip windows, decimation limits, FFT settings, custom ranges, colors),
- Saved manual connection hosts/ports/aliases.

> [!NOTE]
> For security, **connection passwords are never written to disk**, and Android cloud auto-backup is disabled (`android:allowBackup="false"`). See the **[Privacy Policy](../Release%20Policies/privacy-policy.md)** for full details.

---

## 3. Network, Wi-Fi & Firewall Checklist

If LAN auto-discovery does not list your DX+ publisher:

| Requirement | Protocol / Port | Notes |
| :--- | :--- | :--- |
| **mDNS Service Discovery** | UDP `5353` multicast `224.0.0.251` | Ensure Windows Firewall allows UDP `5353` and Wi-Fi access points do **not** enable AP/client isolation or multicast filtering |
| **DXNet Control Port** | TCP `27126` *(default)* | Must be reachable from the client device to the DX+ host |
| **DXNet Streaming (`PUB`) Port** | TCP `27126–27176` *(advertised by `PUB_INFO`)* | Ensure inbound TCP rules on the DX+ host permit the transmitter's `PUB` port |
| **Routed / VPN Subnets** | Manual Host/IP + Port | Multicast mDNS does not traverse routers/VPNs—use **Manual Connection** with the DX+ host IP and control port |
