---
title: "Example: binary, hex and two's complement"
description: Worked example on Riemann. Represent −37 in 8-bit two's complement, check it by inverting and adding one, and see why 100 + (−37) works in binary, with the Programmer tool.
---

# Two's complement

*GCSE and A level computer science / first-year computing · Programmer · Modern Light finish*

## Problem

1. Write 37 in binary and hexadecimal.
2. Find the 8-bit two's complement representation of −37.
3. Show that adding the bit patterns of 100 and −37 gives 63, ignoring any carry out of the 8 bits.

## Part 1

Open Programmer ({{HOME}} {{SQRT}}), choose Dec as the input base ({{TOOLS}} {{1}} {{1}}), and type {{37}} {{=}}.

@shot ex-tc-37 | 37: Dec 37, Hex 25, Oct 45, Bin 0010 0101 | 37 = 0010 0101 = 25 in hex.

$37 = 32 + 4 + 1 = 2^5 + 2^2 + 2^0$, so $37 = 00100101_2 = 25_{16}$.

## Part 2

Choose {{TOOLS}} {{2}} {{6}} (Neg) and type {{37}} {{)}} {{=}}:

@shot ex-tc-neg | Neg(37): Dec −37, Hex FFFFFFDB, Bin 1111 1111 1111 1111 1111 1111 1101 1011 | −37 in 32 bits.

Riemann works in 32 bits; the 8-bit representation is the last byte, **1101 1011** (hex **DB**). Every bit above it is a copy of the sign bit, which is why the hex starts with F's.

By hand: invert the bits of 37 and add 1.

| | Bits |
|---|---|
| 37 | 0010 0101 |
| invert | 1101 1010 |
| add 1 | 1101 1011 |

Read as an unsigned number, 1101 1011 is $219 = 256 - 37$. Choose {{TOOLS}} {{3}} {{4}} (the binary prefix b) and type {{11011011}} {{=}} to check:

@shot ex-tc-byte | b11011011: Dec 219, Hex DB, Oct 333, Bin 1101 1011 | The same byte read as unsigned: 219.

## Part 3

Type {{100}} {{+}} {{TOOLS}} {{2}} {{6}} {{37}} {{)}} {{=}}:

@shot ex-tc-sum | 100 + Neg(37): Dec 63, Hex 3F, Bin 0011 1111 | 100 − 37 = 63.

In 8 bits: $0110\,0100 + 1101\,1011 = 1\,0011\,1111$. The ninth bit (the carry out) is discarded, leaving $0011\,1111 = 63$. Subtraction is addition of the two's complement, so a computer needs only an adder.

## Answer

1. $37 = 0010\,0101_2 = 25_{16}$.
2. $-37 = 1101\,1011$ in 8-bit two's complement (DB in hex).
3. $0110\,0100 + 1101\,1011 = (1)\,0011\,1111 = 63$.

## Try next

8 bits hold −128 to 127. What happens to 100 + 50 in 8-bit arithmetic? The answer, 150, is 1001 0110, which an 8-bit signed number reads as −106: an **overflow**. In 32 bits there is room, so Riemann shows 150; it gives **Can't calculate** only when a result needs more than 32 bits.
