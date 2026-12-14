# Nitishkumar Patil

**RTL Design · Design Verification · SoC Architecture**

Final-year B.E. Electronics & Communication Engineering · MVJCE, Bengaluru · Class of 2027

I design digital hardware in SystemVerilog, verify it against independent reference models, and investigate architectural trade-offs through simulation, formal checks and physical implementation.

**Open to 2027 graduate and internship opportunities** in RTL design, design verification, SoC design and semiconductor engineering.

[LinkedIn](https://linkedin.com/in/nitish-patil0314) · [Verification & reproducibility](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/verification.md) · [Hardware projects](#hardware-and-embedded-projects)

---

## Flagship project — RISC-V Edge AI SoC

[![RV32I and SoC verification](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/actions/workflows/verify.yml) [![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/LICENSE)

[**Explore the SoC**](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge) · [Processor RTL](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction) · [Passing system regression](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/actions/runs/49162533638)

A firmware-driven digital subsystem combining a three-stage RV32I processor, tournament branch prediction, Pravaha AXI4 DMA, a two-layer INT8 inference engine and AXI4-Lite/APB4 peripherals. Firmware stages the model, starts DMA, launches inference and checks results through scratch RAM and GPIO.

| Engineering result | Evidence |
|---|---|
| Processor correctness | 59,471 retired instructions checked against Unicorn **per predictor configuration** (178,413 across three modes) |
| Microarchitecture trade-off | 33.4% fewer branch misses and 4.70% fewer cycles versus bimodal prediction on the original 17-program suite; higher FPGA logic cost |
| Hardware/software integration | Two synthetic models, 36 configuration words, four DMA bursts and 16 inference results verified |
| Trained-model inference | 30/30 bit-exact score vectors and 30/30 correct classifications on one held-out Iris split |

[Predictor benchmarks](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/docs/results.md) · [Application workloads](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/docs/workloads.md) · [Trained classifier](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge/trained) · [Firmware](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/edge/firmware.S)

<details>
<summary>View DMA upload and inference waveform</summary>

[![DMA upload and first inference](https://raw.githubusercontent.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/main/edge/inference.svg)](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge)

</details>

The integrated SoC and trained classifier are verified in simulation; FPGA-targeted synthesis and a board-build flow are available, but physical board validation is not yet claimed.

## Selected RTL and verification projects

| Project | Architecture and verified results |
|---|---|
| [**AXI4 UVM Verification IP**](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP) | Reusable active/passive agents, constrained-random stimulus, ID-aware monitor, byte-level scoreboard and assertions. **432 transactions**, 18/18 defined cross-coverage bins per seed, seven detected fault scenarios and 22 corrupted words. [Verification plan](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/main/docs/verification-plan.md) |
| [**Pravaha — AXI4 Multi-Channel DMA**](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller) | Round-robin arbitration, independent read/write engines, 4 KiB boundary handling and dual-bank buffering. **30.4% fewer transfer cycles** versus single-bank operation across four stall patterns. [Benchmark](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/main/docs/results.md) |
| [**INT8 Neural Network Accelerator**](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator) | Four pipelined MAC lanes, local model storage and shared two-layer inference. **337 end-to-end inferences**, 4,224 bit-exact tile outputs and 11-cycle inference latency. [Architecture](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/docs/architecture.md) |
| [**AXI4-Lite to APB4 Subsystem**](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem) | Independent AW/W buffering, GPIO, interrupt timer and scratch RAM. **669 verified transactions**, all 16 byte masks and 1,294 APB wait cycles. [Waveforms](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem/blob/main/docs/waveforms.md) |
| [**Asynchronous FIFO**](https://github.com/Nitishkumar-eng/Asynchronous-FIFO) | Gray-code pointers and two-stage synchronizers. **6,144 verified word transfers**; unbounded safety proofs for 2×1 and 4×1 configurations, and a 16-step bounded check for 8×16. [Formal harness](https://github.com/Nitishkumar-eng/Asynchronous-FIFO/tree/main/formal) |
| [**Synchronous FIFO — RTL to GDSII**](https://github.com/Nitishkumar-eng/Synchronous-FIFO) | Parameterized FIFO with reference-queue verification at three depths and **6,000 randomized cycles**. Nangate45 synthesis, placement, CTS, routing and GDSII generation. [Physical flow](https://github.com/Nitishkumar-eng/Synchronous-FIFO/tree/main/physical) |

## Engineering trade-offs: from RTL activity to routed power

The INT8 accelerator's operand-isolation experiment reduced multiplier-input transitions by **65.22%** at 75% activation sparsity. However, under the matched sparse workload, post-route VCD-annotated estimated power increased by **3.51%** (0.803 to 0.831 mW).

Both four-lane variants met a 10 ns target; the isolated design reported +6.7202 ns setup slack and +0.0080 ns hold slack. This comparison illustrates why switching proxies, mapped power and routed power must be evaluated separately.

[Pre-layout PPA](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/ppa/results.md) · [Post-route analysis](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/ppa/routed.md)

## Technical focus

| Area | Methods and tools |
|---|---|
| RTL & architecture | Verilog, SystemVerilog, RV32I, pipelines, branch prediction, DMA, fixed-point arithmetic |
| Design verification | UVM, SVA, constrained random, functional coverage, scoreboards, differential verification, fault injection |
| SoC & interfaces | AXI4, AXI4-Lite, APB4, CDC, memory-mapped I/O, RISC-V assembly |
| Formal & implementation | Yosys, Berkeley ABC/PDR, SAT, OpenSTA, OpenROAD, Nangate45, Xilinx 7-series synthesis |
| Automation | Python, Tcl, Icarus Verilog, Verilator, GNU Make, Docker, GitHub Actions |

## Hardware and embedded projects

| Project | Engineering focus |
|---|---|
| [Artix-7 calculator](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/artix.md) | Verilog datapath, physical FPGA bring-up and pin-level debug |
| [Krishibodh](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/krishibodh.md) | Arduino/Raspberry Pi closed-loop farm automation and plant imaging |
| [Zero Trust IoT](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/iot.md) | ESP32 devices, MQTT control, authentication and hash-linked event logging |

## Reproduce the results

See [verification.md](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/verification.md) for test commands, tool versions and expected results across the seven VLSI repositories. Each core project includes implementation and verification sources, an MIT license, and CI evidence. Simulation, synthesis estimates, routed estimates and physical board results are distinguished throughout the portfolio.
