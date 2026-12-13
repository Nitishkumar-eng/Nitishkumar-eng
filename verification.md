# Reproducing the hardware tests

The seven project suites were rerun from clean build directories. The original CPU suite and the extended application suite are listed separately. Use the commands below from the corresponding repository root after installing its dependencies.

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
