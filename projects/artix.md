# Multi-function calculator on Artix-7

**Project brief · Verilog RTL and FPGA bring-up**

The calculator takes user inputs, selects an arithmetic function and presents the result through the FPGA board’s physical interface. The project included implementing the Verilog logic on an Artix-7 device and debugging the board at pin level.

## Verification approach

The arithmetic result and the physical interface are separate checks. For example, a one-hot operand makes a swapped bit position easier to spot than an all-ones value. Applying the same operand pair with different operations helps isolate the function selector from input wiring.

A reproducible board release would need the specific board revision, Verilog sources, pin constraints and expected results for each supported operation. This brief documents the project scope. It does not include a bitstream or claim a measured clock frequency.
