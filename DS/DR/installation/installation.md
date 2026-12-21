# Software Installation

Once hardware and operating system requirements are verified, download the **APEX DR** package from the APEX user portal at [https://users.apexturbine.com/](https://users.apexturbine.com/).

## Available Packages

| Package Pattern | Details |
| :--- | :--- |
| **`apexdr-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DR** remote display client package. |
| **`apexdv-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DV** offline data viewer package. |
| **`apexds-{version}-{arch}.exe` / `.zip` / `.tgz`** | The **APEX DS** data acquisition server package. |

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

Download the **APEX DR** package (`.exe` or `.zip`):

- **Recommended (`.exe` installer):** Run the installer as Administrator to install files and Start Menu shortcuts cleanly. The default installation directory is:

    ```text
    C:\Program Files\APEX
    ```

- **Portable (`.zip` archive):** Extract the archive to your target folder when corporate permissions do not allow running `.exe` installers.

## Installation on Linux

Download the 64-bit **APEX DR** archive (`.tgz` or `.txz`). **APEX DR** installs under `/opt/apex`, with desktop menu links placed under `/usr/share`.

Run the extraction as `root` from the directory containing the downloaded package (replacing the filename with your release version):

```bash
sudo tar -xvf apexdr-<version>-x86_64-1.tgz -C /
```

If the extracted archive includes a post-install setup script, follow the included package `README` instructions to complete desktop integration and remove any temporary `/install` folder afterward.

After installation completes, configure licensing via **[APEX License Manager](licensing.md)** (each running **APEX DR** client requires one **`AEROPLOTS`** seat from a local or floating license server).
