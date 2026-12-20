# Reproducing the hardware tests

The following seven project suites were previously rerun from clean build directories. The original CPU suite and the extended application suite are listed separately. Use the commands below from the corresponding repository root after installing its dependencies.

| Project | Command | Checked result |
|---|---|---|
| [RV32I and SoC](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction) | `make test trained edge-check demo-synth` | 6,167 original and 53,304 application instructions per predictor, two synthetic models and one trained classifier |
| [AXI4-Lite to APB4](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem) | `make figures synth xc7` | 337 writes, 332 reads and no duplicate APB transfers |
| [INT8](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator) | `make all ppa` | 1,056 tile packets, 337 network inferences across 17 models, and two mapped variants |
| [Pravaha](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller) | `python3 regress.py` and the repository UVM workflow | Eight scenarios per seed across four seeds, separate UVM run with zero errors and fatals |
| [AXI4 VIP](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP) | `bash run.sh` with the pinned UVM and Pravaha checkouts | 432 constrained-random transactions plus smoke, DMA and negative tests |
| [Async FIFO](https://github.com/Nitishkumar-eng/Asynchronous-FIFO) | `make test formal` | 6,144 ordered words, two PDR proofs, one bounded proof and a reachability witness |
| [Sync FIFO](https://github.com/Nitishkumar-eng/Synchronous-FIFO) | `make test` and `bash physical/run.sh` | Three depths with 2,000 randomized cycles each, followed by physical implementation in CI |

## Toolchain

Standalone RTL synthesis and formal jobs use Debian trixie Yosys 0.52-2. The UVM jobs use the Verilator Python package 5.48.0 and Accellera UVM commit `78c06547a2a0a29b3dc9dcafae62b75b2ff61544`. The core uses Unicorn 2.1.4. The routed FIFO and INT8 flows use the same OpenROAD Flow Scripts image, including its bundled synthesis tools.

```text
openroad/orfs@sha256:f9aecc32b6c4557b4744998ac249704057c9962327a0437b569736573cb001a3
```

The standalone synthesis figures, routed standard-cell estimates and FPGA logic cell estimates use different technologies and constraints. Do not compare their area numbers directly. All SoC inference results are simulated. The separate Artix-7 calculator was tested on a physical board.

## Arbitration, interrupts, interconnect and address translation

Run each command from the linked repository root. For the crossbar, controller and MMU, use Debian 13 with Make, Python 3, Icarus Verilog 12 and Yosys 0.52-2. For the arbiter, install Verilator 5.48.0 in a Python virtual environment and use a C++ compiler and the matching Yosys ABC package. Each results link points to the tested revision.

| Project | Command | Checked result |
| --- | --- | --- |
| [Round-robin arbiter](https://github.com/Nitishkumar-eng/Round-Robin-Arbiter-SVA) | `make check-archive` | Across 30 runs, 300,590 cycles produced 135,484 accepted transfers. The checker detected all three injected faults. [Results](https://github.com/Nitishkumar-eng/Round-Robin-Arbiter-SVA/blob/51a2fa4eafa64793c8b2ed8bc16e43924f15454a/reports/results.txt) |
| [Configurable interrupt controller](https://github.com/Nitishkumar-eng/Configurable-Interrupt-Controller) | `make check` | Six configurations covered 57,304 cycles. Safety induction passed for 1, 3 and 8 sources. [Results](https://github.com/Nitishkumar-eng/Configurable-Interrupt-Controller/blob/d397b1d0313f7906c56bbf654ce8ac6eb2f43df8/reports/results.txt) |
| [AXI4 crossbar interconnect](https://github.com/Nitishkumar-eng/AXI4-Crossbar-Interconnect) | `make check` | Three seeds completed 768 bursts and 9,245 data beats. Both targets accepted writes together in 372 cycles. Safety checks span ten steps. [Results](https://github.com/Nitishkumar-eng/AXI4-Crossbar-Interconnect/blob/4585c9fc9ac3d3776ea51e48168b5112d9666220/reports/results.txt) |
| [RISC-V Sv32 MMU](https://github.com/Nitishkumar-eng/RISC-V-Sv32-MMU) | `make check` | Five TLB sizes covered 29,772 requests. On a separate eight-page loop within the regression, eight entries yielded 248 hits in 256 loads. [Results](https://github.com/Nitishkumar-eng/RISC-V-Sv32-MMU/blob/0bd7fbf1b13570bff4f748895e2ace9e95d207f1/reports/results.txt) |

## Additional verification suites

These entries point to archived results. The commands run from each repository root after installing the dependencies in the linked project. Use the revision in the evidence URL for a like-for-like reproduction. The profile update checked reports without rerunning these suites.

| Project | Run | Expected observation |
| --- | --- | --- |
| [Multi-core RISC-V NoC SoC](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC) | `make test` then `make directed` | [XY reduction with seed 0 takes 45,101 cycles with one worker and 11,344 with four](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC/blob/993f47b5d36d03ff006b8662420489accd93e634/reports/results.csv). The checked-in ROM supports simulation. |
| [RISC-V L1 data cache](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4) | `make test` | [The RTL matrix totals 85,616 requests over 48 configurations](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4/blob/ef5fbb501496bacfa5502f25ebec2e672eec1708/reports/matrix.csv). UVM is a separate job. |
| [Virtual-channel router](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router) | `make test` then `python3 analysis/audit.py` | [64 runs deliver 122,632 packets with no loss, duplication or intra-packet errors](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router/blob/b609741c1d202e2b4cfcf9f0ff40fa76a552aabf/reports/results.csv). There are 112 inter-packet overtakes. |
| [Scan insertion and ATPG](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator) | `make check` | [245 of 248 modeled stuck-at faults are detected](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator/blob/bb932826f0dd032bfbc7e1265670e55f083b133a/reports/faults.csv). Three are untestable. |
| [SECDED memory controller](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller) | `make lint test` then `make formal` | [156 single-bit repairs and 2,964 detected double-bit cases](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller/blob/a78497d659a0b0335e69eb2c63d4ad1c3fb83387/reports/verification.txt). The formal miter covers combinational logic. |
| [AES-128 accelerator](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator) | `make test` then `make gate` | [The iterative and pipelined cores show 10 and 1 cycles between block transfers under continuous traffic](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator/blob/7d132006fc09bd0522e16e711a0186876de3ceb7/reports/verification.txt). |
| [SiliconLens](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit) | `python3 -m unittest discover -s tests -v` then `python3 -m siliconlens report examples/portfolio.json` | [The source manifest spans 11 repositories](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit/blob/ee392bb78432c0ffc59efa2eb8ec995116166887/examples/sources.json). The routed INT8 power increase exceeds the 2% budget. The optional `--gate` deliberately returns failure. |
| [RISC-V debug module with JTAG](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM) | `make check` | At each of three TCK periods, 3,538 scans produce 1,761 accepted DMI requests. A stalled store commits exactly once. [Test log](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM/blob/ea56348eda64a24bca925ac8bfd5b5ab59a23dec/reports/results.txt) · [Waveform](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM/blob/ea56348eda64a24bca925ac8bfd5b5ab59a23dec/reports/step.svg) |
| [SRAM self-test and repair](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller) | `make check` | The 16 × 8 RTL sweep repairs 512 primary single-fault cases and excludes 64 faulty spares across four fault classes. [Test log](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller/blob/2553f6cc5fd42342fbf0b948b334c4f28c39ca82/reports/verification.txt) · [Waveform](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller/blob/2553f6cc5fd42342fbf0b948b334c4f28c39ca82/reports/repair.svg) |

## Check the portfolio

Run `python3 scripts/check.py` in the profile repository to validate the local references and SVG structure. Add `--reports` to check the pinned public data online. This recalculates reported quantities independently of the rendering code. See the [project directory](docs/projects.md) for experiment conditions and source links.
