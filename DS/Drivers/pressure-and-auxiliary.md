# Pressure Scanners, Parameter Servers & Auxiliary Drivers

These plugins provide steady-state pneumatic pressure scanning, external network parameter bridges, offline file-based acquisition simulation, built-in signal synthesis, and PC audio input.

---

## PSI 9016 / 9021 Pressure Scanners (`psi9016`)

- **License Class:** `PSI_CHANNELS` (`ANY_CHANNELS` fallback)
- **OS Support:** Windows 64-bit and Linux 64-bit.
- **Interface:** Ethernet TCP/IP using the **Optomux** protocol (`port=9000` default).
- **Mapping & Behavior:**
    - **Parameter-only driver** (`0` dynamic channels, `16` parameters per unit).
    - Polls scanner pressures at configurable intervals (`period=100` ms default), supports subset selection (`channels=1-16`), and block-averages values into DS parameter frames.
    - Does **not** support IEEE 1588 PTP timestamp synchronization.

---

## Scanivalve Scanners (`scani`)

- **License Class:** `SCANI_CHANNELS` (`ANY_CHANNELS` fallback)
- **OS Support:** Windows 64-bit and Linux 64-bit.
- **Supported Modules:**

| Driver ID | Hardware Series | Analog Channels | Extra Parameters | Max Sample Rate | Ethernet Protocol Ports |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`scani321x` / `scanidsa`** | DSA 32xx | 16 pressure | Unit metadata | `250 Hz` | Telnet ASCII (`23`) |
| **`scanidsa5000`** | DSA 5000 | 16 pressure | Calibration/status | `5000 Hz` | Telnet (`23`) + Binary stream (`503`) |
| **`scanimps`** | MPS 42xx | 64 pressure | `8` temperature params/ch + **PTP timecode** | `1000 Hz` | Telnet (`23`) + Binary stream (`503`) |

---

## Network Parameter Bridges (`param`, `paramds`)

- **License Class:** `OTHER_CHANNELS` (`ANY_CHANNELS` fallback), plus `PARAMETER_SERVER` on DS when external parameters are active.
- **OS Support:** Windows 64-bit and Linux 64-bit.
- **Mapping:** Parameter-only (`0` dynamic channels, default `10` parameters, configurable via `map=PARAMLIST`).
- **Two Connection Protocols:**
    - **`param`:** Connects to a legacy DS 2.x TCP parameter socket (`localhost:6600` default).
    - **`paramds`:** Subscribes to parameters emitted by another running **APEX DS** server using the DS-to-DR protocol (`server=<HOST>:<CONFIG>`).

---

## File Replay Drivers (`datafile`, `bttfile`)

Offline replay drivers expose recorded data files as virtual acquisition hardware inside DS so plot layouts, limits, triggers, and downstream consumers (`DR`, `DM`, `DO`) can be tested without live sensors:

| Driver ID | Supported Inputs | ApexLM License Pool |
| :--- | :--- | :--- |
| **`apexfile`** | Recorded `.rwx`, `.rwz`, and legacy `.raw` dynamic files | `OTHER_CHANNELS` |
| **`datxfile`** | Recorded `.datx` / `.datx_index` DspCON brick files | `OTHER_CHANNELS` |
| **`bttfile`** | Recorded `.cdt` Blade Tip-Timing (BTT) datasets | `BTT_CHANNELS` |

---

## Built-in Signal Simulator (`simul`, `nsimul`, `simuldll`)

- **License Requirement:** Selecting simulated input (`simul`) in **APEX DS** runs in **evaluation mode**, waiving hardware channel and optional DS feature checkouts (`AEROPLOTS`, `PARAMETER_SERVER`, `RWX_COMPRESSION`, `DS_MANAGER`).
- **Capabilities:**
    - Generates **`32` dynamic channels** and **`4` low-speed parameters** using continuous swept-sine waveforms.
    - Configurable output types (`I16`, `I32`, `F32`), effective bit depth (`bits=8..24`), and multi-card skew testing (`diverge`).
    - Supports amplifier UI mimic modes emulating NI `449x`, `446x`, and `4331` configuration panels.
    - **`nsimul`:** Remote-mode simulator variant for testing multi-host DS connections without physical cards.

---

## PC Sound Card (`sndcard`)

- **License Class:** `OTHER_CHANNELS` (`ANY_CHANNELS` fallback)
- **OS Support:** Windows and Linux (ALSA `asound`).
- **Capabilities:** Uses standard PC audio inputs for `1` or `2` AC-coupled 16-bit channels at **`8000`**, **`11025`**, **`22050`**, or **`44100 Hz`**.

See also: [Driver Matrix Overview](README.md) · [Driver Installation & Channel Licensing](architecture-and-licensing.md)
