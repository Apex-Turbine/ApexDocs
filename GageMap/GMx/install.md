# Install APEX GageMap Next Gen (`GMx`)

For supported platforms (`x86-64` with mandatory **`AVX2`** instruction set support, Windows 10/11 & Windows Server primary OS, 64-bit Linux support, RAM tiers, and the **18-month version support policy**), see **[Software Release Policies](../../Release%20Policies/README.md)** and **[System Requirements](../../Release%20Policies/system-requirements.md)**. For licensing setup, see **[GMx Licensing](flex.md)** and **[APEX License Manager](../../License%20Manager/README.md)**.

## Windows Installation

Download the **GageMap Next Gen (`GMx`)** package (`.exe` or `.zip`) from the **[APEX User Portal](https://users.apexturbine.com/)**:

- **Recommended (`.exe` installer):** Run the installer to set up Start Menu shortcuts and required system files automatically.
- **Portable (`.zip` archive):** Provided for environments where users lack administrator permissions to run an installer. Extract the archive to a writable directory.

## Linux Installation

Download the 64-bit **GageMap Next Gen (`GMx`)** `.tgz` archive and extract all contents to `/` as `root`:

```bash
sudo tar -xvf <gmx-package>.tgz -C /
```

If the archive includes a post-install setup script, follow the included `README` instructions to finish setup.

## FE Model Conversion (`SdrConverter`)

Use the unified **[SDR Converter (`SdrConverter`)](../SDR%20Converter/README.md)** application (installed alongside GageMap or available as a separate package) to convert **ANSYS** (`.rst`/`.rstp`/`.cdb`), **ABAQUS** (`.odb`), and **MSC/NX Nastran** (`.op2`) models into `.sdr` format. Follow the same Windows or Linux installation steps above when installing standalone converter updates.
