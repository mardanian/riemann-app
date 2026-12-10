---
title: "Example: binary, hex and two's complement"
description: "Worked example on Riemann. Represent −37 in 8-bit two's complement, check it by inverting and adding one, and see why 100 + (−37) works in binary, with the Programmer tool."
---

# Two's complement

*GCSE and A level computer science / first-year computing · Programmer · Modern Light finish*

## Problem

1. Write 37 in binary and hexadecimal.
2. Find the 8-bit two's complement representation of −37.
3. Show that adding the bit patterns of 100 and −37 gives 63, ignoring any carry out of the 8 bits.

## Part 1

Open Programmer (++k-home++ ++k-sqrt++), choose Dec as the input base (++k-tools++ ++k-1++ ++k-1++), and type ++k-3+k-7++ ++k-exe++.

<figure class="shot" markdown>
![37: Dec 37, Hex 25, Oct 45, Bin 0010 0101](../assets/shots/ex-tc-37.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">37 = 0010 0101 = 25 in hex.</figcaption>
</figure>

$37 = 32 + 4 + 1 = 2^5 + 2^2 + 2^0$, so $37 = 00100101_2 = 25_{16}$.

## Part 2

Choose ++k-tools++ ++k-2++ ++k-6++ (Neg) and type ++k-3+k-7++ ++k-rp++ ++k-exe++:

<figure class="shot" markdown>
![Neg(37): Dec −37, Hex FFFFFFDB, Bin 1111 1111 1111 1111 1111 1111 1101 1011](../assets/shots/ex-tc-neg.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">−37 in 32 bits.</figcaption>
</figure>

Riemann works in 32 bits; the 8-bit representation is the last byte, **1101 1011** (hex **DB**). Every bit above it is a copy of the sign bit, which is why the hex starts with F's.

By hand: invert the bits of 37 and add 1.

| | Bits |
|---|---|
| 37 | 0010 0101 |
| invert | 1101 1010 |
| add 1 | 1101 1011 |

Read as an unsigned number, 1101 1011 is $219 = 256 - 37$. Choose ++k-tools++ ++k-3++ ++k-4++ (the binary prefix b) and type ++k-1+k-1+k-0+k-1+k-1+k-0+k-1+k-1++ ++k-exe++ to check:

<figure class="shot" markdown>
![b11011011: Dec 219, Hex DB, Oct 333, Bin 1101 1011](../assets/shots/ex-tc-byte.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The same byte read as unsigned: 219.</figcaption>
</figure>

## Part 3

Type ++k-1+k-0+k-0++ ++k-add++ ++k-tools++ ++k-2++ ++k-6++ ++k-3+k-7++ ++k-rp++ ++k-exe++:

<figure class="shot" markdown>
![100 + Neg(37): Dec 63, Hex 3F, Bin 0011 1111](../assets/shots/ex-tc-sum.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">100 − 37 = 63.</figcaption>
</figure>

In 8 bits: $0110\,0100 + 1101\,1011 = 1\,0011\,1111$. The ninth bit (the carry out) is discarded, leaving $0011\,1111 = 63$. Subtraction is addition of the two's complement, so a computer needs only an adder.

## Answer

1. $37 = 0010\,0101_2 = 25_{16}$.
2. $-37 = 1101\,1011$ in 8-bit two's complement (DB in hex).
3. $0110\,0100 + 1101\,1011 = (1)\,0011\,1111 = 63$.

## Try next

8 bits hold −128 to 127. What happens to 100 + 50 in 8-bit arithmetic? The answer, 150, is 1001 0110, which an 8-bit signed number reads as −106: an **overflow**. In 32 bits there is room, so Riemann shows 150; it gives **Can't calculate** only when a result needs more than 32 bits.
