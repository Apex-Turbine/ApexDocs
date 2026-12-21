# Software Installation

Once hardware and operating system requirements are verified, download the required **APEX DS** and hardware driver packages from the APEX user portal at [https://users.apexturbine.com/](https://users.apexturbine.com/).

## Available Packages

| Package Pattern | Details |
| :--- | :--- |
| **`apexds-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DS** data acquisition server package. |
| **`apexdv-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DV** offline data viewer package. |
| **`apexdr-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DR** remote display client package. |
| **`driver-{device}-{version}-{arch}.zip` / `.tgz`** | Optional device-specific hardware driver packages. |
| **`dsapi-{version}.zip`** | Optional DS automation / API package. |

APEX version strings use the format **`YYYY.WW[.PATCH][BUILD]`**:

- **`YYYY`**: Four-digit release year.
- **`WW`**: Week of the year when the release was built.
- **`PATCH`** *(optional)*: Maintenance patch number following the week number.
- **`BUILD`** *(optional, absent on final releases)*: Pre-release indicator (`a` = alpha, `b` = beta, `r` = release candidate).

### Supported Architecture & Package Types

| Tag / Extension | Details |
| :--- | :--- |
| **`win64`** | 64-bit Windows (`x86-64` with `AVX2`). |
| **`x86_64`** | 64-bit Linux (`x86-64` with `AVX2`). |
| **`.exe`** | Self-installing Windows executable (requires administrator privileges). |
| **`.zip`** | Portable Windows archive for manual extraction when installer privileges are unavailable. |
| **`.tgz` / `.txz`** | Linux release archive extracted under `/opt/apex`. |

## Installation on Windows

Download the main **APEX DS**, **DR**, or **DV** package (`.exe` or `.zip`) along with any hardware driver archives (`.zip`) required for your acquisition devices:

- **Recommended (`.exe` installer):** Run the installer as Administrator to install files, Start Menu shortcuts, and system entries cleanly. The default installation directory is:

    ```text
    C:\Program Files\APEX
    ```

- **Portable (`.zip` archive):** Extract the archive to your target folder when corporate permissions do not allow running `.exe` installers.
- **Adding Hardware Driver Packages:** Extract any downloaded driver `.zip` archive directly into the existing **APEX DS** installation folder so its files merge into the installed folder structure (administrator privileges are required if DS was installed under `C:\Program Files\APEX`).

Some hardware drivers require installing third-party vendor software (for example, NI-DAQmx or Zadig WinUSB binding for Caddmas USB units). Review the vendor driver documentation in [Hardware Device Drivers](../../Drivers/README.md) before launching acquisition.

## Installation on Linux

Download the 64-bit **APEX DS**, **DR**, or **DV** archive (`.tgz` or `.txz`) and any required hardware driver packages. APEX DS suite packages install under `/opt/apex`, with desktop menu links placed under `/usr/share`.

Run the extraction as `root` from the directory containing the downloaded package (replacing the filename with your release version):

```bash
sudo tar -xvf apexds-<version>-x86_64-1.tgz -C /
```

If the extracted archive includes a post-install setup script (such as for kernel modules or desktop menu shortcuts), follow the included package `README` instructions to complete setup and remove any temporary `/install` folder afterward.

> [!NOTE]
> - Hardware drivers that ship Linux kernel module sources require matching kernel headers and `make` / build tools to compile for the running kernel.
> - Third-party vendor libraries (where applicable) must be installed before launching **APEX DS**. Consult [Hardware Device Drivers](../../Drivers/README.md) for per-device prerequisites.
> - After installation completes, configure licensing via **[APEX License Manager](licensing.md)**.
