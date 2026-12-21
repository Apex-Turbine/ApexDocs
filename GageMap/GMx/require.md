# Requirements

> [!IMPORTANT]
> For current **APEX** platform requirements—including mandatory **64-bit `x86-64` with `AVX2`**, OS support, GPU guidance, and the **18-month release lifecycle**—see **[Master System Requirements](../../Release%20Policies/system-requirements.md)** and **[Software Release Policies](../../Release%20Policies/README.md)**.

## Operating Systems

- **Windows (Primary Supported OS):** **Windows 11 (64-bit)** and **Windows 10 (64-bit, supported LTSC / current servicing channels)**. Legacy end-of-life Windows releases (Windows 7, 8/8.1, Vista, XP) and 32-bit operating systems are not supported.
- **Linux:** Supported 64-bit `x86-64` Linux distributions (such as modern RHEL/Rocky/AlmaLinux 8+ and Ubuntu 22.04/24.04 LTS) with standard X11 desktop and font libraries installed.

## Hardware Recommendations

Only 64-bit builds are available; ARM and non-`x86-64` processors are not supported.

- **CPU:** **8–32+ cores** (`>= 3.0 GHz`), 64-bit `x86-64` with mandatory **`AVX2`** support (Intel 4th Gen Core / Xeon E5 v3 or newer; AMD Zen / Ryzen / EPYC or newer).
- **RAM:** **32 GB minimum / 64–128+ GB recommended** for large multi-million-DOF cyclic or modal `.sdr` models and sensor optimization.
- **Storage:** **1–4 TB fast NVMe scratch SSD** recommended for large FEA conversions and optimization runs.
- **Display & Graphics:** `1920 x 1080` or higher recommended (`1280 x 1024` minimum) with a discrete workstation graphics card (`8+ GB` VRAM recommended for large 3D FE models).

See also: [Install GMx](install.md) · [GMx Licensing](flex.md) · [Master System Requirements](../../Release%20Policies/system-requirements.md)
