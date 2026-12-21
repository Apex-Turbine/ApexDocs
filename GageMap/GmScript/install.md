# Install & License GmScript

For supported platforms (`x86-64` with mandatory **`AVX2`**), RAM recommendations, and the **18-month release lifecycle**, see **[Master System Requirements](../../Release%20Policies/system-requirements.md)**.

## Installation

### Windows Installation

Download the **`GmScript`** package (`.exe` or `.zip`) from the **[APEX User Portal](https://users.apexturbine.com/)**:

- **Installer (`.exe`)**: Recommended for standard workstations; configures Start Menu shortcuts and system files automatically.
- **Portable Archive (`.zip`)**: Provided for environments where users lack administrator permissions to run an installer. Extract all files into a writable directory.

### Linux Installation

Download the 64-bit **`GmScript`** `.tgz` archive and extract all contents to `/` as `root`:

```bash
sudo tar -xvf <gmscript-package>.tgz -C /
```

If the archive includes a post-install setup script, follow the included `README` instructions to finish setup.

---

## Licensing (`GMSCRIPT`)

> [!WARNING]
> **Legacy FLEXlm / FlexNet Discontinuation — October 2027**
> Legacy licensing using **FLEXlm / FlexNet** (`lmgrd`, `lmstat`, `lmdiag`, `lmtools`, `.lic` files, and `27000@host` servers) will be **discontinued as of October 2027**. All product versions going forward will exclusively use **[APEX License Manager](../../License%20Manager/README.md)** (`ApexLM`).

`GmScript` supports **[APEX License Manager (ApexLM)](../../License%20Manager/README.md)** and legacy **FlexNet Publisher** *(discontinued October 2027)*. At startup, `GmScript` checks out its license and logs licensing status and maintenance expiration dates to both console output and the script log file. If no valid license can be obtained, `GmScript` exits immediately with a non-zero exit code.

### APEX License Manager (ApexLM)

See [APEX License Manager](../../License%20Manager/README.md), [Workstation & Server Setup](../../License%20Manager/setup-and-server.md), [CLI Reference](../../License%20Manager/cli-reference.md), and [Web UI & Offline Reservations](../../License%20Manager/web-ui-and-reservations.md) for full details.

- **Registered Application**: `GMSCRIPT`, license category `GMSCRIPT`.
- **Required Feature**: `GMSCRIPT` (GM Scripting entitlement).
- **Operating Modes**: `LOCAL`, `PASSTHROUGH` (with offline **Reserve** tab leases up to 30 days), and `SERVER`.
- **Default Ports & Admin UI**:
    - `27884` (`APEXLM_PORT`): Local workstation ApexLM client port.
    - `27885` (`APEXLM_SERVER_PORT`): Central server service port.
    - `27886` (`APEXLM_SERVER_LISTEN`): External listen port for `PASSTHROUGH` workstations.
    - `http://127.0.0.1:27887/` (`APEXLM_MANAGEMENT_PORT`): Local loopback Web Admin UI for loading your APEX license file, inspecting active seats, and configuring `PASSTHROUGH` / `LOCAL` modes (`http://127.0.0.1:27888/` on dedicated server hosts).
- **Version Enforcement**: The `GmScript` software version must not exceed the `YYYY.MM` version authorized in your APEX license file.

### Legacy FlexNet Publisher *(Discontinued October 2027)*

- **Environment Variable**: Set `GMSCRIPT_FLEX_SERVER` (or `LM_LICENSE_FILE`) to `27000@host` or the path to a FlexNet `.lic` file.
- **Token Cost / Feature**: `GMSCRIPT` (40 `ANALYSIS` tokens in legacy token-based FlexNet licensing, or standalone `GMSCRIPT` feature).
- **Server Utilities**: Managed with `lmgrd`, `lmstat`, `lmdiag`, and `lmtools` (Windows). See [GM Licensing](../GM/flex.md) for the full `LMUtils` command reference.

---

## Runtime Requirements & Command-Line Usage

### Command-Line Syntax

```text
GmScript [-h] [--help] [-?] [--doc] [-v] [--version] [--affinity <n>] <filename.lua>
```

| Option / Argument | Description |
| --- | --- |
| `-h`, `--help`, `-?` | Print command-line usage and exit. |
| `--doc` | Launch the GmScript documentation assistant. |
| `-v`, `--version` | Print the `GmScript` version string and exit. |
| `--affinity <n>` | Set CPU affinity value for execution. |
| `<filename.lua>` | Path to the Lua script to execute (exactly one script per invocation; script must define a global `main()` function). |

### System & Third-Party Dependencies

- **Linux Display Server**: On Linux systems, `GmScript` requires an active X11 `DISPLAY` connection (for headless servers, run under `xvfb-run` or export a valid `DISPLAY`).
- **FE Converter Runtimes** (when using `GM.ansys()` or `GM.sdrconverter()`):
    - **ANSYS**: ANSYS 2019 R2 or newer runtime libraries must be available on `PATH` / `LD_LIBRARY_PATH` (see [ANSYS Converter Guide](../SDR%20Converter/ansys.md)).
    - **ABAQUS**: Required Abaqus runtime libraries (see [ABAQUS Converter Guide](../SDR%20Converter/abaqus.md)) must be available on `PATH` / `LD_LIBRARY_PATH`.
- **MATLAB Exports**: Exporting `.mat` files via `GM.export()` requires a local MATLAB installation available on the system library path.
