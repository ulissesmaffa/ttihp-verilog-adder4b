## How it works

This project implements a 4-bit synchronous binary adder
with carry-in and carry-out.

The design includes input and output registers operating
on the rising edge of the clock signal.

The circuit performs the following operation:

SUM = A + B + CIN

The four least significant bits of the result are
available at the SUM outputs, while the most significant
bit corresponds to the carry-out (COUT).

The circuit uses an active-low synchronous reset
at the Tiny Tapeout interface.

The target clock frequency is 40 MHz.

The design is implemented using Verilog and targets
the IHP SG13G2 130 nm technology.

## How to test

The input and output signals are assigned as follows:

- ui_in[3:0]: Operand A
- ui_in[7:4]: Operand B
- uio_in[0]: Carry-in (CIN)
- uo_out[3:0]: Sum (SUM)
- uo_out[4]: Carry-out (COUT)

Testing procedure:

1. Set the reset signal rst_n to 0.
2. Apply at least one rising clock edge.
3. Release the reset by setting rst_n to 1.
4. Apply the desired values of A, B and CIN.
5. Apply two rising clock edges.
6. Verify the SUM and COUT outputs.
7. Repeat with different input combinations.

For example:

A = 15, B = 15, CIN = 1

Expected results:

SUM = 15
COUT = 1

## External hardware

No additional hardware is required when using the
Tiny Tapeout demonstration board.

External switches, LEDs and a clock generator may
also be used for functional testing.
