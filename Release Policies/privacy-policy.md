# Privacy Policy — DXNet-Rx & DXNet Control

**Effective Date:** December 15, 2026 · **Last Updated:** December 15, 2026  
**Publisher / Developer:** **APEX Testing Technologies, Inc.** *(Store publisher display name: `APEX Testing`)*

> [!NOTE]
> **Summary:** **DXNet-Rx** and **DXNet Control** do **not** collect, transmit, sell, rent, or share personal data, usage analytics, advertising identifiers, or telemetry with **APEX Testing Technologies, Inc.** or any third party. Both applications operate strictly on your device and over your organization's local area network (LAN) with user-selected **APEX DX+** instrumentation hosts (or completely offline using their built-in Demo Modes).

---

## Covered Applications

This Privacy Policy applies to the following cross-platform applications published by **APEX Testing Technologies, Inc.** (`APEX Testing`):

| Application | Description | Google Play Package ID | Microsoft Store Package Identity | Platforms |
| :--- | :--- | :--- | :--- | :--- |
| **DXNet-Rx** | Real-time DXNet telemetry and dynamic signal analysis viewer | `com.apextesting.dxnetrx` | `APEXTesting.DXNet-Rx` | Android, Windows 10/11 (x64) |
| **DXNet Control** | Remote APEX DX+ test-cell fleet control, event recording, scalar telemetry, and audit monitor | `com.apextesting.dxnetcontrol` | `APEXTesting.DXNet-Ctrl` | Android, Windows 10/11 (x64) |

---

## 1. Information We Do Not Collect

**APEX Testing Technologies, Inc.** does **not** collect, store on APEX servers, sell, or share any personal or device information from **DXNet-Rx** or **DXNet Control**. Specifically, neither application:

- Requires an APEX cloud account, registration, or internet sign-in;
- Collects or transmits personal identifiers, device identifiers, or usage telemetry to APEX or third-party servers;
- Includes third-party advertising networks, behavioral analytics SDKs, or cross-app tracking frameworks;
- Accesses your precise or coarse GPS location, camera, microphone, contacts, calendar, SMS/call logs, or photo library; or
- Automatically uploads diagnostic or crash reports to APEX.

---

## 2. Local Network (LAN) Communications (User-Initiated)

Both **DXNet-Rx** and **DXNet Control** are industrial engineering companion tools designed to communicate solely over your organization's private local area network (LAN) or corporate VPN with **APEX DX+** hosts that you select (or offline using their built-in simulated Demo Modes):

- **mDNS Local Service Discovery**: When scanning the LAN, the applications listen on local multicast DNS (`224.0.0.251`, UDP port `5353`) to discover local `_dxnet._tcp.local` telemetry transmitters (both apps) and `_dxcontrol._tcp.local` remote control servers (`DXNet Control`). Multicast discovery packets stay within your local network segment.
- **DXNet Telemetry (`DXNet-Rx` & `DXNet Control`)**: Connects directly over TCP or WebSocket (default control port `27126` and advertised streaming ports `27126–27176`) to user-selected LAN hosts using the **DXNet** protocol solely to retrieve stream catalogs, live engineering measurements, and channel/modal limit statuses. If a user-configured host requires authentication, the optional password is transmitted directly to that LAN host in transient memory only and is **never written to disk**.
- **DXNet Remote Manager / Control (`DXNet Control` only)**: Connects directly over TCP (default port `27100+`) to user-selected LAN **APEX DX+** hosts to send operator acquisition/recording commands, event numbers, event flags, and operator-entered test-cell metadata (such as Test Cell/Rig, Test ID, Event Notes, and Classification). During the host operator-approval handshake, **DXNet Control** transmits your locally configured **Operator Username** and **Controller Hostname** (defaulting to the device's local OS username and machine name, both editable by the user) directly to the selected **APEX DX+** host so the local host operator can identify and approve or deny the remote control session.

---

## 3. Data Stored Locally on Your Device

All settings, workspace layouts, and logs created by the applications remain strictly on your device inside the operating system's private application data directory (`FileSystem.AppDataDirectory`).

### DXNet-Rx Local Files

| Local File | Purpose & Contents |
| :--- | :--- |
| `dxnet-rx-workspace.json` | Visual theme preference, dashboard page names and layouts, plot/tile configurations, and saved LAN host/port/alias connection profiles. **Connection passwords are never written to disk.** |
| `dxnet-rx-crash.log` *(Windows desktop only)* | Local unhandled-exception diagnostic log written only if a fatal desktop crash occurs; never transmitted automatically. |

### DXNet Control Local Files

| Local File | Purpose & Contents |
| :--- | :--- |
| `dxnet-control-workspace.json` | Visual theme preference, user-editable Operator Username and Controller Hostname, saved LAN control/telemetry host profiles, default test-cell event metadata and custom flags, and configured scalar telemetry widgets. **Connection passwords are never written to disk.** |
| `dxnet-control-audit.jsonl` | Local timestamped Operator Audit Log recording remote commands, host approval outcomes, state transitions, event numbers/notes, and errors. |
| `dxnet-control-log-*.csv` / `dxnet-control-report-*.txt` | User-initiated audit log exports created locally and copied to the system clipboard **only** when you explicitly click **`Export CSV`** or **`Export Report`** in the **`Log`** tab. |
| `dxnet-control-crash.log` *(Windows desktop only)* | Local unhandled-exception diagnostic log written only if a fatal desktop crash occurs; never transmitted automatically. |

### Android Cloud Auto-Backup Disabled

Both Android applications explicitly declare `android:allowBackup="false"` in `AndroidManifest.xml`. This prevents Android Auto Backup from uploading local workspace configurations, saved LAN host endpoints, or audit logs to Google Drive or other cloud backup services.

---

## 4. Device Permissions & Capabilities

Neither application requests dangerous runtime Android permissions (such as Location, Camera, Microphone, Contacts, or External Storage). Only the following minimal platform permissions and capabilities are declared:

| Platform | Permission / Capability | Purpose |
| :--- | :--- | :--- |
| **Android** | `android.permission.INTERNET` | Establish direct LAN TCP/WebSocket connections to user-selected **APEX DX+** / **DXNet** hosts. |
| **Android** | `android.permission.ACCESS_NETWORK_STATE` | Detect network availability and enumerate active LAN network interfaces. |
| **Android** | `android.permission.ACCESS_WIFI_STATE` | Inspect Wi-Fi interface availability for LAN discovery and connection diagnostics. |
| **Android** | `android.permission.CHANGE_WIFI_MULTICAST_STATE` | Acquire Android's `WifiManager.MulticastLock` while scanning for local `_dxnet._tcp.local` and `_dxcontrol._tcp.local` services via mDNS (`224.0.0.251:5353`). |
| **Windows** | `runFullTrust` *(Microsoft Store MSIX)* | Required by the WinUI 3 / .NET MAUI desktop runtime for direct local-area-network TCP/UDP sockets, mDNS multicast discovery, and local application-data file persistence. |

---

## 5. Data Retention, User Control & Deletion

Because **APEX Testing Technologies, Inc.** does not collect or store any application data on APEX servers, you retain complete control over all data stored on your device:

- **Clear Plots & Audit Logs In-App**:
    - Click or tap **`Clear`** in the dashboard / **`Data`** tab of either app to remove all active plots and update your saved workspace.
    - Click or tap **`Clear`** in the **`Log`** tab of **DXNet Control** to erase local Operator Audit Log entries.
- **Delete All Local Application Data**:
    - **Android**: Open **Settings → Apps → DXNet-Rx** (or **DXNet Control**) **→ Storage & cache → Clear storage**, or uninstall the application.
    - **Windows**: Reset or uninstall the app via **Windows Settings → Apps → Installed apps**, or remove the local application data files under `%LOCALAPPDATA%`.
- **Organization-Managed DX+ Hosts**: Any operator identifiers, event metadata, or control records sent over your private LAN to your organization's own **APEX DX+** acquisition systems are stored and governed exclusively under your organization's internal IT and data-retention policies, not by APEX.

---

## 6. Data Security

We design **DXNet-Rx** and **DXNet Control** to minimize sensitive data exposure:

- Connection passwords are held in transient session memory only and are never persisted to disk.
- Android cloud auto-backup is disabled (`android:allowBackup="false"`).
- No third-party advertising, behavioral analytics, or remote telemetry SDKs are embedded; bundled third-party components are strictly local UI rendering, vector graphics, and LAN networking libraries.
- Because both applications communicate over direct local network sockets, **APEX** recommends running them only on trusted, firewalled private test-cell LANs or encrypted corporate VPNs managed by your organization.

---

## 7. App Store Platforms & Operating System Diagnostics

When you install, update, or run **DXNet-Rx** or **DXNet Control** via **Google Play** (operated by Google LLC) or the **Microsoft Store** (operated by Microsoft Corporation), those platform operators may independently collect store transaction, installation, device compatibility, or OS-level crash/diagnostic information in accordance with their own privacy policies and your device privacy settings. **APEX Testing Technologies, Inc.** receives only aggregated, anonymized crash and stability metrics through Google Play Console or Microsoft Partner Center when enabled by your platform settings.

---

## 8. Children's Privacy

**DXNet-Rx** and **DXNet Control** are professional industrial engineering and test-cell monitoring tools intended for adult engineering and operations personnel (aged 18 and older). Neither application is directed to children under the age of 13 (or the applicable age of digital consent in your jurisdiction), and **APEX Testing Technologies, Inc.** does not knowingly collect personal information from children.

---

## 9. International & Regional Privacy Rights (GDPR, CCPA / CPRA)

Because **DXNet-Rx** and **DXNet Control** do not collect, transmit to APEX, sell, or share personal information with third parties, **APEX Testing Technologies, Inc.** does not process personal data from these applications for sale, cross-context behavioral advertising, or automated profiling under the EU/UK General Data Protection Regulation (**GDPR**), the California Consumer Privacy Act / California Privacy Rights Act (**CCPA / CPRA**), or similar privacy laws.

If you voluntarily contact **APEX** Technical Support by email, telephone, or the APEX User Portal regarding these applications, we use the information you provide solely to respond to your inquiry and provide support. You may request access to, correction of, or deletion of your support correspondence at any time using the contact details below.

---

## 10. Changes to This Privacy Policy

We may update this Privacy Policy from time to time to reflect application enhancements, platform store requirements, or legal changes. Any updates will be published on this page with a revised **Last Updated** date at the top of the document.

---

## 11. Contact Information

If you have questions, concerns, or requests regarding this Privacy Policy or the privacy practices of **DXNet-Rx** and **DXNet Control**, please contact:

- **Company**: **APEX Testing Technologies, Inc.**
- **Email**: [support@apexturbine.com](mailto:support@apexturbine.com)
- **Telephone**: `+1 (931) 486-0081`
- **Website**: [https://apexturbine.com/](https://apexturbine.com/)

---

See also: [Software Release Policies](README.md) · [Software License Agreement (SLA)](software-license-agreement.md) · [DXNet-Rx Documentation](../DXNet-Rx/README.md) · [DXNet Control Documentation](../DXNet-Control/README.md)
