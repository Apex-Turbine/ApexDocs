# Software Requirements

> [!IMPORTANT]
> **Supported Operating Systems & 18-Month Release Lifecycle**: **64-bit Windows (Windows 10 / 11)** is **APEX's** primary supported OS, with **64-bit Linux** supported on selected applications and services, and every released version maintained for no more than **18 months**. See **[Master System Requirements & OS Matrix](../../../Release%20Policies/system-requirements.md)** and **[Software Release Policies](../../../Release%20Policies/README.md)** for authoritative current OS support before deploying.

## Windows Support

- **Primary Supported Desktop OS:** **Windows 11 (64-bit)** and **Windows 10 (64-bit, supported LTSC / current servicing channels)**.
- **Server / Headless Hosts:** **Windows Server 2022 (64-bit)** and **Windows Server 2019 (64-bit)**.
- **Architecture:** 64-bit `x86-64` processor with **`AVX2`** instruction set support.
- No separate runtime packages are required for **APEX DR**.
- Legacy end-of-life Windows versions (Windows 7, 8/8.1, Vista, XP) and 32-bit operating systems are **not supported** on current **APEX DR** releases.

## Linux Support

Current **APEX DR** Linux packages target **64-bit `x86-64` (`AVX2`)** Linux distributions (such as modern RHEL/Rocky/AlmaLinux 8+ and Ubuntu 22.04/24.04 LTS releases) with standard X11 desktop and font libraries installed.

## Recommended Client Hardware

Because **APEX DR** is a remote display client (acquisition and disk storage run on the remote **APEX DS** server), standard desktop workstation hardware is sufficient:

- **CPU:** 4+ cores (`>= 2.5 GHz`), 64-bit `x86-64` with `AVX2`
- **RAM:** **4 GB minimum / 8–16 GB recommended**
- **Storage:** `120+ GB` SSD
- **Display & Graphics:** `1280 x 1024` minimum (`1920 x 1080` or higher recommended) with hardware-accelerated graphics for smooth live multi-plot displays

See also: [Software Installation](installation.md) · [Software Licensing](licensing.md) · [Master System Requirements](../../../Release%20Policies/system-requirements.md)
