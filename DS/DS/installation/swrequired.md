# Software Requirements

> [!IMPORTANT]
> **Supported Operating Systems & 18-Month Release Lifecycle**: **64-bit Windows (Windows 10 / 11)** is **APEX's** primary supported OS, with **64-bit Linux** supported on selected applications and services, and every released version maintained for no more than **18 months**. See **[Master System Requirements & OS Matrix](../../../Release%20Policies/system-requirements.md)** and **[Software Release Policies](../../../Release%20Policies/README.md)** for authoritative current OS support before deploying.

Keep in mind that many DS-supported acquisition devices require third-party vendor driver packages whose OS requirements may further constrain supported operating system releases.

## Windows Support

- **Primary Supported Desktop OS:** **Windows 11 (64-bit)** and **Windows 10 (64-bit, supported LTSC / current servicing channels)**.
- **Server / Headless Hosts:** **Windows Server 2022 (64-bit)** and **Windows Server 2019 (64-bit)**.
- **Architecture:** 64-bit `x86-64` processor with **`AVX2`** instruction set support.
- No separate runtime package installations are required for the core **APEX DS** desktop application; install any vendor hardware runtimes required for your acquisition devices (such as NI-DAQmx or VTI utilities).
- Legacy end-of-life Windows versions (Windows 7, 8/8.1, Vista, XP) and 32-bit operating systems are **not supported** on current **APEX DS** releases.

## Linux Support

Current **APEX DS** Linux packages target **64-bit `x86-64` (`AVX2`)** Linux distributions. Modern LTS distributions (such as RHEL/Rocky/AlmaLinux 8+ and Ubuntu 22.04/24.04 LTS) with standard X11 desktop and font libraries are supported; verify availability of vendor drivers for your target distribution before deploying.

> [!NOTE]
> Some DS device driver packages include kernel module sources that must be built and installed for your running Linux kernel. APEX targets current LTS kernel releases; verify kernel compatibility when deploying hardware requiring kernel modules.

> [!WARNING]
> If a Linux host automatically updates its kernel, installed APEX device driver kernel modules **will** stop loading until they are rebuilt and reinstalled (`make && make install`, typically under `/opt/apex/ds/modules`) against the new kernel headers.

See also: [Hardware Requirements](hwrequired.md) · [Software Installation](installation.md) · [Master System Requirements](../../../Release%20Policies/system-requirements.md)
