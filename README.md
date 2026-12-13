# Nitishkumar Patil

**RTL design and verification · Bengaluru · B.E. Electronics and Communication Engineering, MVJCE ’27**

I design processor and accelerator RTL in SystemVerilog. I use firmware, reference models, fault injection and formal checks to find out where a design breaks.

## [RISC-V Edge AI SoC](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge)

My three-stage RV32I processor runs firmware that loads an INT8 model through Pravaha DMA, launches inference, reads the scores back through APB scratch RAM and writes them to GPIO.

[![DMA upload and first inference](https://raw.githubusercontent.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/main/edge/inference.svg)](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge)

- **Trained model** · A quantized Iris classifier produced 30/30 bit-exact score vectors and classified all 30 samples correctly on one held-out split in RTL simulation. [Model and scores](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge/trained)
- **Processor verification** · I checked each retired instruction against Unicorn in three predictor configurations. The tournament predictor reduced misses from 509 to 339 on the original 17 programs. On three larger kernels, it saved 1,054 cycles overall but lost two cycles on insertion sort. [Application results](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/docs/workloads.md)
- **Integration** · Two synthetic models, 36 configuration words, four DMA bursts and 16 GPIO results passed alongside the trained test. [Firmware](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/main/edge/firmware.S) · [CI](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/actions/runs/49162533638)

## RTL and verification projects

| Project | Design decision and evidence |
|---|---|
| [INT8 accelerator](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator) | Four MAC lanes serve both layers. Operand isolation reduced multiplier-input transitions by 65.22% at 75% sparsity. With identical sparse traffic, routed power rose 3.51% (0.803 to 0.831 mW). The isolated tile met a 10 ns target with +6.7202 ns setup and +0.0080 ns hold slack. [Pre-layout PPA](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/ppa/results.md) · [Routed VCD power analysis](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/ppa/routed.md) |
| [Pravaha AXI4 DMA](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller) | Two banks overlap AXI reads and writes. The [three-channel benchmark](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/main/docs/results.md) took 30.4% fewer cycles than the single-bank version. Four stall seeds exercise eight scenarios each. |
| [AXI4 UVM verification IP](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP) | A byte scoreboard and ID-aware monitor check out-of-order traffic. Three seeds each covered 18/18 planned cross bins. Seven injected faults and 22 corrupted words were detected. [Verification plan](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/main/docs/verification-plan.md) |
| [AXI4-Lite to APB4 subsystem](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem) | Independent AW and W capture lets reads progress during partial writes. The regression checked 669 completions, all 16 byte masks and 1,294 wait cycles. [Waveforms](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem/blob/main/docs/waveforms.md) |
| [Asynchronous FIFO](https://github.com/Nitishkumar-eng/Asynchronous-FIFO) | Independent symbolic clocks and a reference queue check ordering and flags. Unbounded safety proofs cover 2×1 and 4×1 configurations. The 8×16 default passed 16 bounded steps. [Formal harness](https://github.com/Nitishkumar-eng/Asynchronous-FIFO/tree/main/formal) |
| [Synchronous FIFO](https://github.com/Nitishkumar-eng/Synchronous-FIFO) | A shift-register scoreboard checks depths 2, 5 and 8. The [Nangate45 physical flow](https://github.com/Nitishkumar-eng/Synchronous-FIFO/actions/runs/49162041033) produces DEF and GDSII. |

[Regression notes](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/verification.md) · [GitHub Actions and tool versions](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/verification.md#toolchain)

## Hardware beyond simulation

| Project | Engineering focus |
|---|---|
| [Artix-7 calculator](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/artix.md) | Verilog datapath and pin-level FPGA bring-up |
| [Krishibodh](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/krishibodh.md) | Closed-loop farm automation and plant imaging |
| [Zero Trust IoT](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/iot.md) | ESP32 devices, MQTT control and event logging |
