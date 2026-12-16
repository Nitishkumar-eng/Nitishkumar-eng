<p><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/banners/mobile-studies.svg"><img width="100%" src="assets/banners/profile-studies.svg" alt="Nitishkumar Patil · RTL Design · Design Verification · SoC Architecture · Final-year B.E. Electronics and Communication Engineering · Class of 2027   ·   Bengaluru, India"></picture></p>

I’m a final-year ECE student at MVJ College of Engineering, Bengaluru. My focus is digital hardware: processor architecture, RTL design and verification. I use simulation, formal checks and implementation reports to compare design choices.

**Open to 2027 graduate roles and internships in RTL design, verification and SoC engineering.**

[LinkedIn](https://linkedin.com/in/nitish-patil0314) · [All 16 VLSI / EDA repositories](docs/projects.md) · [Reproduction guide](verification.md)

## Selected work

<p><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/banners/results-small.svg"><img width="100%" src="assets/banners/results.svg" alt="3.98× RTL speedup · 4 vs 1 worker · 30/30 bit-exact score vectors · 85,616 requests checked · 11 hardware repositories"></picture></p>

<p align="center"><a href="https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC"><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/projects/quad-small.svg"><img width="55%" src="assets/projects/quad-studies.svg" alt="Multi-core RISC-V NoC SoC · Four RV32I cores on a wormhole mesh 3.98× RTL speedup · 4 vs 1 worker 4,096 inputs · XY reduction · seed 0"></picture></a> <a href="https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge"><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/projects/edge-small.svg"><img width="43%" src="assets/projects/edge-studies.svg" alt="RISC-V Edge AI SoC · Firmware loads INT8 weights through DMA 30/30 bit-exact score vectors RTL simulation · Iris holdout · seed 42"></picture></a></p>

<p align="center"><a href="https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4"><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/projects/cache-small.svg"><img width="43%" src="assets/projects/cache.svg" alt="RISC-V L1 data cache · AXI4 dirty miss and four-beat refill 85,616 requests checked RTL sweep · 48 cache configurations"></picture></a> <a href="https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit"><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/projects/lens-small.svg"><img width="55%" src="assets/projects/lens.svg" alt="SiliconLens · Context checks before PPA comparisons 11 hardware repositories Archived reports + one FIFO rerun"></picture></a></p>

**Evidence**  ·  [Worker scaling](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC/blob/993f47b5d36d03ff006b8662420489accd93e634/reports/results.csv)  ·  [Iris scores](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/342b9d670990d3897bff5a8f454b01d6e1f88c14/edge/trained/results.txt)  ·  [Cache sweep](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4/blob/ef5fbb501496bacfa5502f25ebec2e672eec1708/reports/matrix.csv)  ·  [Source manifest](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit/blob/ee392bb78432c0ffc59efa2eb8ec995116166887/examples/sources.json)

## Two design decisions

<p align="center"><a href="https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/19ef0895f4d57add75a7095933388342bd84b6b3/docs/results.md"><img width="48%" src="assets/charts/dma.svg" alt="Pravaha RTL cycles, single vs dual bank, four seeds and 816 bytes total. 1205 vs 839."></a> <a href="https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/e242c47086567d179271debc8c454e4b359d74f4/ppa/routed.md"><img width="48%" src="assets/charts/int8.svg" alt="INT8 post-route estimated mW, baseline vs isolated, 256 sparse packets. 0.8029834 vs 0.8311893."></a></p>

**Pravaha** overlaps reads and writes across two banks. The two-bank design finished sooner on every seed. [See the AXI transfers](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/19ef0895f4d57add75a7095933388342bd84b6b3/docs/waveforms/boundary-split.svg).

**INT8** operand isolation raised estimated power on this sparse trace. For this workload, I’d keep the baseline. Both tiles used Nangate45 at 10 ns with post-route gate activity. [See the SiliconLens comparison budget](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit/blob/ee392bb78432c0ffc59efa2eb8ec995116166887/examples/portfolio.json).

## Engineering practice

<p><picture><source media="(max-width: 743px), (min-width: 768px) and (max-width: 1079px)" srcset="assets/banners/practice-small.svg"><img width="100%" src="assets/banners/practice.svg" alt="Architecture / SystemVerilog · RV32I pipelines / Prediction · Cache replacement · Integration / AXI4 bursts · APB4 peripherals / DMA · Clock-domain crossings · Verification / UVM · Differential tests · Formal / Scan ATPG · ECC fault injection · Implementation / Yosys · OpenSTA · OpenROAD / Python · Tcl automation"></picture></p>

[Browse all projects and results](docs/projects.md) · [AXI4 test plan](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/f15390ca22825bf9f6d37fcc2d07737bf682443c/docs/verification-plan.md) · [FIFO proofs](https://github.com/Nitishkumar-eng/Asynchronous-FIFO/blob/712e6be99148b9daf47fbed5eec8f73aa77b5b2d/formal/results.txt) · [ECC fault tests](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller/blob/a78497d659a0b0335e69eb2c63d4ad1c3fb83387/reports/verification.txt)

## Explore the project library

**Processor & interconnect** · [RV32I branch prediction](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction) · [NoC router](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router) · [JTAG debug](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM)

**SoC interfaces** · [AXI4 DMA](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller) · [AXI4-Lite / APB4](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem)

**Verification & CDC** · [AXI4 UVM VIP](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP) · [Asynchronous FIFO](https://github.com/Nitishkumar-eng/Asynchronous-FIFO) · [Synchronous FIFO](https://github.com/Nitishkumar-eng/Synchronous-FIFO)

**Test & reliability** · [Scan / ATPG](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator) · [SECDED ECC](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller) · [SRAM BIST / BISR](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller)

**Accelerators** · [INT8 neural network](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator) · [AES-128](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator)

The digital designs are evaluated in simulation, formal checks or implementation flows as documented; estimates are not silicon measurements. The separate Artix-7 calculator brief describes physical board work.

### On the bench

[Artix-7 calculator](projects/artix.md) · [Krishibodh automation](projects/krishibodh.md) · [ESP32 and MQTT prototype](projects/iot.md)
