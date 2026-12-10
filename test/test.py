# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, ClockCycles


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting 4-bit registered adder test")

    # Clock: 25 ns (40 MHz)
    clock = Clock(dut.clk, 25, unit="ns")
    cocotb.start_soon(clock.start())

    # Initial conditions
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Active-low reset
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)

    assert int(dut.uo_out.value) == 0

    # Release reset
    dut.rst_n.value = 1

    # Test vectors: A, B, CIN
    test_vectors = [
        (0, 0, 0),
        (1, 2, 0),
        (3, 4, 0),
        (5, 6, 1),
        (7, 8, 0),
        (7, 8, 1),
        (15, 15, 0),
        (15, 15, 1),
    ]

    for a, b, cin in test_vectors:

        await FallingEdge(dut.clk)

        # Assign inputs
        dut.ui_in.value = (b << 4) | a
        dut.uio_in.value = cin

        # Capture inputs
        await RisingEdge(dut.clk)

        # Register the result
        await RisingEdge(dut.clk)

        # Allow outputs to settle
        await FallingEdge(dut.clk)

        expected = a + b + cin
        actual = int(dut.uo_out.value)

        dut._log.info(
            f"A={a}, B={b}, CIN={cin}, "
            f"Expected={expected}, Actual={actual}"
        )

        assert actual == expected, (
            f"Incorrect result: {a} + {b} + {cin}"
        )

        assert int(dut.uio_oe.value) == 0

    dut._log.info("All adder tests passed")
