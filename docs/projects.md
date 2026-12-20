# Project directory

[Portfolio](../README.md) · [Reproduction guide](../verification.md)

Project names open the current source. Evidence links pin the reviewed revision. All cycle and inference results below come from simulation.

## Selected work

### [Multi-core RISC-V NoC SoC](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC)

Four RV32I tiles share a 2 × 2 wormhole mesh. Each tile serves remote accesses to its own 1 KiB scratchpad.

**45,101 → 11,344 cycles (3.98×)** · RTL · XY routing, seed 0. One and four workers return the same sum over 4,096 inputs.

[Results](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC/blob/993f47b5d36d03ff006b8662420489accd93e634/reports/results.csv) · [wave.svg](https://github.com/Nitishkumar-eng/Multi-Core-RISC-V-NoC-SoC/blob/993f47b5d36d03ff006b8662420489accd93e634/reports/wave.svg)

### [RISC-V Edge AI SoC](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/tree/main/edge)

RV32I firmware stages weights in SRAM. Pravaha DMA loads a two-layer INT8 network and firmware writes the scores to APB RAM.

**30/30 bit-exact score vectors** · RTL · One stratified Iris split, seed 42. The checker compares integer scores against Python and classifications against labels.

[Results](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/342b9d670990d3897bff5a8f454b01d6e1f88c14/edge/trained/results.txt) · [inference.svg](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/342b9d670990d3897bff5a8f454b01d6e1f88c14/edge/inference.svg)

### [RISC-V L1 data cache](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4)

A blocking 1–8 KiB cache supports one, two or four ways, LRU replacement and both write policies. DMA staging and MMIO bypass the cache.

**85,616 requests across 48 configurations** · RTL · The sweep counts requests across all capacity, associativity and write-policy combinations. The UVM run is separate.

[Results](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4/blob/ef5fbb501496bacfa5502f25ebec2e672eec1708/reports/matrix.csv) · [dirty.svg](https://github.com/Nitishkumar-eng/RISC-V-L1-Cache-Controller-AXI4/blob/ef5fbb501496bacfa5502f25ebec2e672eec1708/reports/dirty.svg)

### [SiliconLens](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit)

Python and Tcl collect tool reports. The analysis checks experiment compatibility before calculating deltas, recording history and generating HTML.

**11 repositories · 2% power budget** · Report analysis · Only the FIFO synthesis runs afresh. Other inputs are archived evidence. The INT8 power change exceeds the configured budget.

[Source manifest](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit/blob/ee392bb78432c0ffc59efa2eb8ec995116166887/examples/sources.json) · [Comparison settings](https://github.com/Nitishkumar-eng/SiliconLens-EDA-Analysis-Toolkit/blob/ee392bb78432c0ffc59efa2eb8ec995116166887/examples/portfolio.json)

## Processors and interconnect

### [RV32I processor](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction)

Three-stage pipeline with tournament prediction and differential checking against Unicorn.

RTL · The original 17 programs took 6,898 hybrid cycles versus 7,238 bimodal. Application kernels are separate.

[Results](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/342b9d670990d3897bff5a8f454b01d6e1f88c14/docs/results.md) · [architecture.svg](https://github.com/Nitishkumar-eng/RISC-V-Dynamic-Branch-Prediction/blob/342b9d670990d3897bff5a8f454b01d6e1f88c14/docs/architecture.svg)

### [RISC-V debug module with JTAG](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM)

A single-hart RV32I debug module supports halt, resume, register access and single-step through a JTAG transport. It implements an educational subset.

At each of three TCK periods, 3,538 scans produce 1,761 accepted DMI requests. A stalled store commits exactly once.

[Results](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM/blob/ea56348eda64a24bca925ac8bfd5b5ab59a23dec/reports/results.txt) · [step.svg](https://github.com/Nitishkumar-eng/RISC-V-Debug-Module-JTAG-DTM/blob/ea56348eda64a24bca925ac8bfd5b5ab59a23dec/reports/step.svg)

### [Virtual-channel router](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router)

Credit flow control and XY or west-first routing on 2 × 2 and 4 × 4 meshes.

RTL · 122,632 packets across 64 runs. Zero losses, duplicates or within-packet order errors. The sweep recorded 112 packet overtakes.

[Results](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router/blob/b609741c1d202e2b4cfcf9f0ff40fa76a552aabf/reports/results.csv) · [traffic.svg](https://github.com/Nitishkumar-eng/Network-on-Chip-Virtual-Channel-Router/blob/b609741c1d202e2b4cfcf9f0ff40fa76a552aabf/reports/traffic.svg)

### [Pravaha AXI4 DMA](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller)

Round-robin channel selection with overlapping reads and writes.

RTL · Three 68-byte copies per seed with identical backpressure seeds in both designs. Pravaha RTL cycles, single vs dual bank, four seeds and 816 bytes total. 1205 vs 839.

[Results](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/19ef0895f4d57add75a7095933388342bd84b6b3/docs/results.md) · [boundary-split.svg](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/19ef0895f4d57add75a7095933388342bd84b6b3/docs/waveforms/boundary-split.svg)

### [AXI4-Lite to APB4](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem)

A bridge buffers address and data independently and drives GPIO, timer and scratch RAM.

The waveform covers a write with data arriving before its address.

[Results](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem/blob/a31537f9e338f065ca4f96496ae81b82c3be4e27/docs/architecture.svg) · [write.svg](https://github.com/Nitishkumar-eng/AXI4-Lite-to-APB4-SoC-Subsystem/blob/a31537f9e338f065ca4f96496ae81b82c3be4e27/docs/write.svg)

### [Round-robin arbiter](https://github.com/Nitishkumar-eng/Round-Robin-Arbiter-SVA)

A stalled grant stays with its requester. The priority mask rotates after an accepted transfer.

Across 30 runs, 300,590 cycles produced 135,484 accepted transfers. The checker detected all three injected faults.

[Results](https://github.com/Nitishkumar-eng/Round-Robin-Arbiter-SVA/blob/51a2fa4eafa64793c8b2ed8bc16e43924f15454a/reports/results.txt) · [wave.svg](https://github.com/Nitishkumar-eng/Round-Robin-Arbiter-SVA/blob/51a2fa4eafa64793c8b2ed8bc16e43924f15454a/reports/wave.svg)

### [Configurable interrupt controller](https://github.com/Nitishkumar-eng/Configurable-Interrupt-Controller)

A single APB4 target tracks pending and active interrupts. An edge arriving during service queues another notification.

Six configurations covered 57,304 cycles. Safety induction passed for 1, 3 and 8 sources.

[Results](https://github.com/Nitishkumar-eng/Configurable-Interrupt-Controller/blob/d397b1d0313f7906c56bbf654ce8ac6eb2f43df8/reports/results.txt) · [wave.svg](https://github.com/Nitishkumar-eng/Configurable-Interrupt-Controller/blob/d397b1d0313f7906c56bbf654ce8ac6eb2f43df8/reports/wave.svg)

### [AXI4 crossbar interconnect](https://github.com/Nitishkumar-eng/AXI4-Crossbar-Interconnect)

Two initiators share two targets. Independent read and write arbiters retain ownership through the final response.

Three seeds completed 768 bursts and 9,245 data beats. Both targets accepted writes together in 372 cycles. Safety checks span ten steps.

[Results](https://github.com/Nitishkumar-eng/AXI4-Crossbar-Interconnect/blob/4585c9fc9ac3d3776ea51e48168b5112d9666220/reports/results.txt) · [wave.svg](https://github.com/Nitishkumar-eng/AXI4-Crossbar-Interconnect/blob/4585c9fc9ac3d3776ea51e48168b5112d9666220/reports/wave.svg)

### [RISC-V Sv32 MMU](https://github.com/Nitishkumar-eng/RISC-V-Sv32-MMU)

A two-level page-table walker fills a fully associative TLB and checks access permissions on hits.

Five TLB sizes covered 29,772 requests. On a separate eight-page loop within the regression, eight entries yielded 248 hits in 256 loads.

[Results](https://github.com/Nitishkumar-eng/RISC-V-Sv32-MMU/blob/0bd7fbf1b13570bff4f748895e2ace9e95d207f1/reports/results.txt) · [wave.svg](https://github.com/Nitishkumar-eng/RISC-V-Sv32-MMU/blob/0bd7fbf1b13570bff4f748895e2ace9e95d207f1/reports/wave.svg)

## Datapaths and implementation

### [INT8 neural accelerator](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator)

Two dense layers share a four-lane MAC tile. The power experiment isolates the tile.

OpenROAD · Nangate45 typical, 10 ns, extracted parasitics and zero-delay gate VCD. The estimate excludes delay-dependent glitches. INT8 post-route estimated mW, baseline vs isolated, 256 sparse packets. 0.8029834 vs 0.8311893.

[Results](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/e242c47086567d179271debc8c454e4b359d74f4/ppa/routed.md) · [isolation.svg](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/e242c47086567d179271debc8c454e4b359d74f4/docs/waveforms/isolation.svg)

### [AES-128 accelerator](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator)

A reused round and an unrolled pipeline implement the same encryption function.

RTL · With continuous traffic and no stalls, the designs accept blocks every 10 cycles and every cycle respectively. Both first transfer at edge 11.

[Results](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator/blob/7d132006fc09bd0522e16e711a0186876de3ceb7/reports/verification.txt) · [transfers.svg](https://github.com/Nitishkumar-eng/AES-128-Hardware-Accelerator/blob/7d132006fc09bd0522e16e711a0186876de3ceb7/reports/transfers.svg)

### [Synchronous FIFO](https://github.com/Nitishkumar-eng/Synchronous-FIFO)

Parameterized queue with a reference model and a Nangate45 physical design flow.

The clock constraint is a design target. The physical flow runs in CI.

[Results](https://github.com/Nitishkumar-eng/Synchronous-FIFO/blob/905ee81fbe881f7ed37d5579e5a05e8c7895df28/physical/constraint.sdc)

## Verification and reliability

### [AXI4 UVM verification IP](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP)

Active and passive agents, ID tracking, assertions and a byte scoreboard check burst traffic.

The directed read waveform shows reversed responses for outstanding requests. Coverage applies to the defined test plan.

[Results](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/f15390ca22825bf9f6d37fcc2d07737bf682443c/docs/verification-plan.md) · [reads.svg](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/f15390ca22825bf9f6d37fcc2d07737bf682443c/docs/waveforms/reads.svg)

### [SECDED memory controller](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller)

Background scrubbing and fault injection exercise correction and preservation of uncorrectable words.

RTL · Across four payloads, 156 single-bit repairs and 2,964 detected double-bit cases. The separate formal proof covers the combinational codec.

[Results](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller/blob/a78497d659a0b0335e69eb2c63d4ad1c3fb83387/reports/verification.txt) · [scrub.svg](https://github.com/Nitishkumar-eng/SECDED-ECC-Memory-Controller/blob/a78497d659a0b0335e69eb2c63d4ad1c3fb83387/reports/scrub.svg)

### [Scan insertion and ATPG](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator)

Scan insertion, stuck-at simulation and pattern compaction for an accumulator.

Fault simulation · 245 of 248 modeled faults detected. The denominator includes three untestable faults.

[Results](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator/blob/bb932826f0dd032bfbc7e1265670e55f083b133a/reports/faults.csv) · [scan.svg](https://github.com/Nitishkumar-eng/DFT-Scan-ATPG-Fault-Simulator/blob/bb932826f0dd032bfbc7e1265670e55f083b133a/reports/scan.svg)

### [SRAM self-test and repair](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller)

The controller tests primary and spare rows before it redirects accesses. The test destroys stored data.

The 16 × 8 RTL sweep repairs 512 primary single-fault cases and excludes 64 faulty spares across four fault classes.

[Results](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller/blob/2553f6cc5fd42342fbf0b948b334c4f28c39ca82/reports/verification.txt) · [repair.svg](https://github.com/Nitishkumar-eng/SRAM-BIST-BISR-Controller/blob/2553f6cc5fd42342fbf0b948b334c4f28c39ca82/reports/repair.svg)

### [Asynchronous FIFO](https://github.com/Nitishkumar-eng/Asynchronous-FIFO)

Gray pointers cross independent clocks through two-stage synchronizers.

Formal · ABC PDR proved safety at depths 2 and 4 with one-bit data. The 8 × 16 check is bounded to 16 steps. Analog metastability is outside this model.

[Results](https://github.com/Nitishkumar-eng/Asynchronous-FIFO/blob/712e6be99148b9daf47fbed5eec8f73aa77b5b2d/formal/results.txt)

## Other software

### [Document compliance analyzer](https://github.com/Nitishkumar-eng/MSRIT_IDEATHON)

Compares document structure and formatting with a template.

### [Shree](https://github.com/Nitishkumar-eng/shree)

An e-commerce application with order tracking and invoicing.

## Hardware and embedded systems

[Artix-7 calculator](../projects/artix.md) · [Krishibodh automation](../projects/krishibodh.md) · [ESP32 and MQTT prototype](../projects/iot.md)

The calculator brief documents board bring-up. The other briefs describe embedded prototypes. No FPGA throughput or measured silicon power is claimed for the simulated SoCs.

## Evidence boundaries

Generic Yosys cell counts describe logic structure. Technology mapping uses a specific library or FPGA family. Routed timing and power estimates depend on extracted interconnect, corner and activity. Compare only matching experiments.

[README design system](design.md)
