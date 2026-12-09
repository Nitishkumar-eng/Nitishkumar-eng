# Digital design and verification


I build RTL for neural network inference, memory transfers and clock-domain crossings. My testbenches focus on what happens when a receiver stalls, a buffer fills up or a bus transaction fails.

## Selected hardware projects

### [Energy-Efficient INT8 Neural Network Accelerator](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator)

I built a two-layer INT8 accelerator that stores weights locally and reuses four SystemVerilog MAC lanes. I checked 337 inferences across 17 models and 1,056 individual output tiles against a Python reference. At 75% activation sparsity, holding idle multiplier inputs reduced operand-register bit transitions by **65.22%** across three simulation seeds.

[Architecture](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/docs/architecture.md) · [Switching activity and synthesis](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/blob/main/docs/results.md) · [Output waveforms](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator#output-waveforms) · [Passing regression](https://github.com/Nitishkumar-eng/Energy-Efficient-INT8-Neural-Network-Accelerator/actions/runs/48381865244)

### [Pravaha · AXI4 multi-channel DMA](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller)

A round-robin DMA engine with independent AXI read and write paths. Two alternating banks let one burst fill while another drains. In a three-channel simulation across four stall patterns, the same transfers took **30.4% fewer cycles** than the single-bank version.

[Architecture and waveforms](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller#architecture) · [Benchmark and synthesis](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/main/docs/results.md) · [UVM test](https://github.com/Nitishkumar-eng/AXI4-Based-Multi-Channel-DMA-Controller/blob/main/uvm/uvm_top.sv)

### [AXI4 UVM Verification IP](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP)

I use SystemVerilog constraints to generate byte, halfword and word transfers, including unaligned INCR starts and bursts up to 256 beats. The monitor matches responses by ID while a byte-level scoreboard checks the data. Three regression seeds each hit all 18 planned direction, burst and length bins.

[Verification plan](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/blob/main/docs/verification-plan.md) · [Out-of-order waveforms](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP#outstanding-transactions) · [Regression results](https://github.com/Nitishkumar-eng/AXI4-UVM-Verification-IP/actions/runs/48289663522)

### [Asynchronous FIFO](https://github.com/Nitishkumar-eng/Asynchronous-FIFO)

A dual-clock queue with Gray-coded pointers and two-stage synchronizers. The scoreboard checks word order across three clock ratios, including coincident edges and repeated pointer wraps.

### [Synchronous FIFO](https://github.com/Nitishkumar-eng/Synchronous-FIFO)

A parameterized Verilog FIFO tested at depths 2, 5 and 8. The [physical design flow](https://github.com/Nitishkumar-eng/Synchronous-FIFO/tree/main/physical) takes the default configuration through synthesis, placement, clock-tree synthesis and routing with OpenROAD.


**Tools I use** · Verilog, SystemVerilog, UVM, Python, Icarus Verilog, Verilator and Yosys

## Hardware beyond simulation

| Project | Engineering focus |
|---|---|
| [Artix-7 calculator](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/artix.md) | Verilog datapath and pin-level FPGA bring-up |
| [Krishibodh](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/krishibodh.md) | Closed-loop farm automation and plant imaging |
| [Zero Trust IoT](https://github.com/Nitishkumar-eng/Nitishkumar-eng/blob/main/projects/iot.md) | ESP32 devices, MQTT control and event logging |
