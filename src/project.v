`default_nettype none

module tt_um_ulissesmaffa_adder_4b (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    adder_4b u_adder (
        .clk      (clk),
        .rst      (~rst_n),
        .a_in     (ui_in[3:0]),
        .b_in     (ui_in[7:4]),
        .cin_in   (uio_in[0]),
        .sum_out  (uo_out[3:0]),
        .cout_out (uo_out[4])
    );

    assign uo_out[7:5] = 3'b000;
    assign uio_oe      = 8'b00000000;
    assign uio_out     = 8'b00000000;

    wire _unused = &{ena, uio_in[7:1], 1'b0};

endmodule
