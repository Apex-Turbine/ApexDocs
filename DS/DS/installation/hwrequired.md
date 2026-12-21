# Hardware Requirements

> [!IMPORTANT]
> **Current Architecture & RAM Policy**: For current **APEX** platform requirements—including the mandatory **64-bit `x86-64` with `AVX2` instruction set** requirement, workload-tiered RAM (`32–64+ GB` recommended for high-channel-count live acquisition), storage throughput, and OS matrices—see **[Master System Requirements & Hardware Recommendations](../../../Release%20Policies/system-requirements.md)** and the **[18-Month Release Policy](../../../Release%20Policies/README.md)**.

Use the per-channel scaling rules below alongside the master workload tiers when sizing **APEX DS** acquisition workstations. Channel count and sample rate trade off directly: twice the channel count at half the sample rate requires comparable CPU, memory, and disk write bandwidth.

## CPU

- **Architecture:** 64-bit **`x86-64`** processor with mandatory **`AVX2`** support (Intel 4th Gen Core / Xeon E5 v3 or newer, 2016+ recommended; AMD Zen / Ryzen / EPYC or newer).
- **Recommended Sizing:**
    - Standard acquisition (`<= 32` ch): **6–8+ cores** (`>= 3.0 GHz`)
    - High-channel-count acquisition (`64–256+` ch @ `100–200+ kHz`): **12–24+ high-clock cores** (`>= 3.5 GHz` sustained)
    - As a baseline scaling rule, allocate at least **1,000 CPU Mark** per unit of **16 channels at `200 kHz`** (component benchmarks available at [cpubenchmark.net](https://www.cpubenchmark.net)).

## Memory (RAM)

- **Recommended System RAM:**
    - Standard acquisition (`<= 32` ch): **8 GB minimum / 16–32 GB recommended**
    - High-channel-count acquisition (`64–256+` ch @ `100–200+ kHz`): **32–64+ GB multi-channel DDR4/DDR5**
- **Per-Channel Scaling Formula:** Budget at least **1–2 GB of RAM for each additional unit of 16 channels at `200 kHz`** (plus ring-buffer headroom if live DSP, FFT, Campbell, or pre-trigger buffering is enabled).

## Graphics / Display

- **Display Resolution:** `1280 x 1024` minimum (`1920 x 1080` or higher recommended).
- **GPU:** Hardware-accelerated graphics card strongly recommended for smooth live multi-plot rendering, spectral waterfalls, and high-channel-count displays (discrete **NVIDIA** or **AMD** workstation graphics recommended for high-channel-count rigs).

## Storage & Write Bandwidth

Use a dedicated high-endurance **NVMe SSD** (or SSD RAID) capable of sustaining **at least `3x`** your aggregate peak write rate to absorb filesystem flushes and continuous `.rwx` / `.pkx` chunk writes without buffer overruns.

- Typical sustained sequential write throughput:
    - Mechanical hard drive (legacy/archive only): ~`50 MB/s`
    - SATA SSD: ~`500 MB/s`
    - NVMe SSD / RAID: **`500 MB/s` to `2+ GB/s`** (recommended for high-channel-count rigs)

> [!NOTE]
> **Example:** `32` simultaneous channels at `200 kHz` (raw + peak storage, ~`13 MB/s`) require at least **`39 MB/s`** sustained sequential write bandwidth. `256` channels require **`315+ MB/s`** sustained write bandwidth, making NVMe SSD storage essential.
