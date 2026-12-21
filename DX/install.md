# Install APEX DX

Verify your workstation meets the **[System Requirements](require.md)** (64-bit Windows 10/11 primary or supported 64-bit Linux, `x86-64` processor with **`AVX2`** support) before installing.

## Windows Installation

Download the **APEX DX** package (`.exe` or `.zip`) from the APEX user portal ([https://users.apexturbine.com/](https://users.apexturbine.com/)):

- **Recommended (`.exe` installer):** Run the installer executable to configure Start Menu shortcuts and required system files automatically.
- **Portable (`.zip` archive):** If corporate policies prevent running installers, extract the `.zip` archive to your chosen directory; it contains all files needed to run **APEX DX**.

## Linux Installation

### Installer (`.run`)

1. Download the **APEX DX** Linux installer (`.run`).
2. Grant execute permissions and launch the installer:

    ```bash
    chmod +x DXInstaller.run
    sudo ./DXInstaller.run
    ```

3. Follow the on-screen prompts to install to the default `/opt/Apex` directory.

### Archive (`.tgz`)

1. Download the **APEX DX** `.tgz` archive and extract all contents to `/` as `root`:

    ```bash
    sudo tar -xvf <apexdx-package>.tgz -C /
    ```

2. Ensure all extracted files (including documentation, plugins, and filters) remain in place inside the installation directory. If the archive includes a post-install setup script, follow the included `README` instructions to finish setup.

> [!NOTE]
> **APEX DX** requires an active license to run. After installation, configure **[APEX License Manager](licensing.md)** (Web Admin UI at `http://127.0.0.1:27887/`).
