# Driver Installation & Channel Licensing

## Driver Installation & Search Paths

**APEX DS** loads vendor acquisition drivers automatically at startup when matching hardware or project configurations are selected. Supported hardware drivers are installed with the APEX DS package into the application `plugins` directory.

If you deploy a custom or updated driver package provided by APEX support, DS searches the following locations in order:

1. Application executable directory
2. `plugins/` and `../plugins/` relative to the executable
3. The directory specified by the `EDASPLUGINS` environment variable
4. `$EDASTOOLS/plugins` (when `EDASTOOLS` is set)
5. Per-user plugin directory (`~/.apex/plugins` on Linux; `Application Data/APEX/plugins` on Windows)

After installing a vendor runtime (such as NI-DAQmx, VTI chassis utilities, or a USB WinUSB binding), restart **APEX DS** so newly available devices appear in the hardware setup list.

---

## Local & Remote Chassis Deployment

Some acquisition hardware uses legacy 32-bit vendor software, specialized kernel drivers, or a dedicated remote chassis controller (such as a LabVIEW Real-Time PXI controller or a separate Linux acquisition host). **APEX DS** supports three deployment modes transparently:

| Deployment Mode | How It Works | Typical Usage |
| :--- | :--- | :--- |
| **Direct (Local)** | DS connects directly to locally attached PCIe, PXIe, USB, or networked Ethernet/LXI hardware on the same workstation. | Standard NI PXIe/cDAQ/USB, VTI Ethernet, MeCalc, HGL, Datatel, Scanivalve, and PSI setups |
| **Local Helper** | DS automatically launches a local helper process to isolate legacy 32-bit vendor drivers or OS-specific libraries. | 64-bit Windows DS communicating with 32-bit General Standards cards |
| **Remote Chassis Host** | A dedicated acquisition host runs the hardware service on TCP port **`18400`**, streaming data over the network to DS. | Connecting Linux or Windows DS servers to remote NI PXI/PXIe or LabVIEW Real-Time chassis |

When deploying a remote chassis host, ensure TCP port **`18400`** is open between the DS workstation and the remote controller.

---

## Channel Licensing & Hardware Entitlements

Individual hardware drivers do not require standalone license files. Channel and device entitlements are managed centrally through **[APEX License Manager (`ApexLM`)](../../License%20Manager/README.md)** (legacy FLEXlm / `lmgrd` support will be **discontinued as of October 2027**).

### 1. Per-Vendor Channel Pools (`<VENDOR>_CHANNELS` → `ANY_CHANNELS`)

When you start acquisition on physical hardware, **APEX DS** requests channel seats matching the active vendor families:

1. DS totals the active channels per hardware vendor and requests seats from the matching vendor pool (for example, **`NI_CHANNELS`** or **`VTI_CHANNELS`**).
2. If a vendor-specific pool does not have enough available seats, DS releases that partial request and automatically checks out the total active channel count from the universal **`ANY_CHANNELS`** pool (legacy `APEXDS_CHANNELS_ANY`).
3. If neither pool contains sufficient seats, acquisition will not arm and DS displays a licensing message indicating the shortfall.

| Hardware Vendor / Family | ApexLM Channel Pool | Supported Driver Groups |
| :--- | :--- | :--- |
| Advantech | `ADVTECH_CHANNELS` | `adv17x4` |
| Astech DSR | `ASTECH_CHANNELS` | `astechdsr` |
| Blade Tip-Timing Replay | `BTT_CHANNELS` | `bttfile` |
| Caddmas USB | `CADDMAS_CHANNELS` | `caddmas3x8`, `caddmas8x4` |
| Concurrent DSCC | `CC_CHANNELS` | `ccurdscc` |
| Datatel Telemetry | `DATATEL_CHANNELS` | `datatel` |
| General Standards | `GS_CHANNELS` | `gsdaq` |
| IMC Cronos | `IMC_CHANNELS` | `imcdevice` |
| Tasler LTT24 | `LTT_CHANNELS` | `lttdevice` |
| MeCalc Quantus | `MECALC_CHANNELS` | `mecalc` |
| National Instruments | `NI_CHANNELS` | `ni*`, `rni44xx` |
| Replay, Parameters & Audio | `OTHER_CHANNELS` | `datafile`, `param`, `paramds`, `sndcard` |
| Pacific Instruments | `PACIFIC_CHANNELS` | `pi7000` |
| PSI Pressure Scanners | `PSI_CHANNELS` | `psi9016` |
| Scanivalve Scanners | `SCANI_CHANNELS` | `scani*` |
| TEAC WX-7000 | `TEAC_CHANNELS` | `wx7000` |
| VTI Instruments | `VTI_CHANNELS` | `vtex`, `vtitc` |

### 2. Simulator Mode Exemption

Running **APEX DS** in **Simulator Mode (`simul`)** waives hardware channel pool and optional DS feature checkouts (`AEROPLOTS`, `PARAMETER_SERVER`, `RWX_COMPRESSION`, `DS_MANAGER`). This lets you build project setups, verify displays, and train operators without consuming live hardware licenses.

### 3. Hardware Serial Entitlements

Certain APEX license files restrict acquisition to specific authorized chassis or module serial numbers (or authorize all units for a vendor when issued with a wildcard entitlement). Supported vendor families include `mecalc`, `scanivalve`, `datatel`, `hgl`, `pacific`, `ni`, `dewesoft`, `ps9016`, and `vti`. Serial matching is case-insensitive.

If you replace a chassis or add a new serialized module, contact APEX support with the new hardware serial number to update your APEX license file.

See also: [Driver Matrix Overview](README.md) · [APEX DS Licensing](../DS/installation/licensing.md)
