---
title: "Programmer — binary, hex, two's complement and logic"
description: "Riemann's Programmer tool: 32-bit integer arithmetic in decimal, hexadecimal, octal and binary at once, two's complement with Neg, bitwise and, or, xor, xnor and Not, number prefixes, and a grid of the 32 bits you can toggle."
---

# Programmer

Programmer works with whole numbers as a computer stores them: 32-bit signed integers. It shows every value in decimal, hexadecimal, octal and binary at once, and has the bitwise logic operations used in computer science. Open it with ++k-home++ ++k-sqrt++ (badge C). Screenshots on this page use the **Ivory** finish.

There are two tabs, **Calc** and **Bits**; switch with ++k-tabl++ ++k-tabr++.

## The Calc tab

The second line is what you type; below it are the value in **Dec**, **Hex**, **Oct** and **Bin**. The highlighted row is the **input base**, the base the digits you type are in. ++k-up++ ++k-down++ change the input base (or use ++k-tools++ › **Base…**); what you have typed is converted to the new base.

<figure class="shot" markdown>
![Programmer: 32-bit signed; 1F and b10110; Dec 22, Hex 16 (selected), Oct 26, Bin 0001 0110](../assets/shots/prog-calc.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">1F and b10110, typed in hexadecimal, is 22.</figcaption>
</figure>

Type digits with the number keys; in Hex, the digits A to F are ++k-alpha++ with the keys whose blue letters are A to F (++k-x++ ++k-frac++ ++k-sqrt++ ++k-pow++ ++k-sq++ ++k-exp++). Keys that are not digits of the input base are ignored (an 8 in Oct or Bin, for example). ++k-add++ ++k-sub++ ++k-mul++ ++k-div++ and brackets work as usual, with whole-number results. Press ++k-exe++ (or ++k-ok++) to calculate, ++k-del++ to delete the last digit or word, and ++k-ac++ to clear.

### Example: base conversions

An IPv4 address byte of 192, typed in Dec, is C0 in hex and 1100 0000 in binary. A web colour #FF8800, typed in Hex as ++k-alpha+k-exp++ ++k-alpha+k-exp++ ++k-8++ ++k-8++ ++k-0++ ++k-0++ ++k-exe++, is 16746496 in decimal.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![192: Dec 192, Hex C0, Oct 300, Bin 1100 0000](../assets/shots/prog-192.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">192 in every base.</figcaption>
</figure>
<figure class="shot" markdown>
![FF8800: Dec 16746496, Hex FF8800, Oct 77704000, Bin 1111 1111 1000 1000 0000 0000](../assets/shots/prog-hex.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The colour #FF8800.</figcaption>
</figure>
</div>

Check: $192 = 128 + 64 = 2^7 + 2^6$, and $\text{FF8800}_{16} = 255\times65536 + 136\times256 = 16746496$.

## The TOOLS menu

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Programmer menu: Base…, Logic…, Number prefix…, Clear](../assets/shots/prog-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span>.</figcaption>
</figure>
<figure class="shot" markdown>
![Logic: and, or, xor, xnor, Not, Neg](../assets/shots/prog-logic.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span>: Logic.</figcaption>
</figure>
</div>

- **Base…**: the input base, Dec, Hex, Oct or Bin.
- **Logic…**: the bitwise operations **and**, **or**, **xor** and **xnor** (between two numbers), and **Not(** (flip every bit) and **Neg(** (the two's complement negative).
- **Number prefix…**: d, h, o or b in front of a number gives that one number in another base, whatever the input base: `1F and b10110` mixes hex and binary.
- **Clear**: clears the line.

<figure class="shot" markdown>
![Number prefix: d decimal, h hexadecimal, o octal, b binary](../assets/shots/prog-prefix.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-3">3</kbd></span>: Number prefix.</figcaption>
</figure>

### Example: two's complement

How is −5 stored in 32 bits? In Dec, choose ++k-tools++ ++k-2++ ++k-6++ (Neg), type ++k-5++ ++k-rp++ ++k-exe++.

<figure class="shot" markdown>
![Neg(5): Dec −5, Hex FFFFFFFB, Oct 37777777773, Bin 1111 … 1111 1011](../assets/shots/prog-neg.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">−5 is FFFFFFFB: invert the bits of 5 (…0101 → …1010) and add 1.</figcaption>
</figure>

The last byte, 1111 1011, is also −5 in 8-bit two's complement. Not(5) gives FFFFFFFA, one less: $-x = \text{Not}(x) + 1$.

### Example: a subnet mask

A computer has the address 192.168.10.77 on a network with mask 255.255.255.0. The network address is the address **and** the mask. In Hex the address is C0A80A4D and the mask FFFFFF00, so type ++k-alpha+k-sqrt++ ++k-0++ ++k-alpha+k-x++ ++k-8++ ++k-0++ ++k-alpha+k-x++ ++k-4++ ++k-alpha+k-pow++, choose ++k-tools++ ++k-2++ ++k-1++ (and), type six ++k-alpha+k-exp++ and ++k-0++ ++k-0++, and press ++k-exe++:

<figure class="shot" markdown>
![C0A80A4D and FFFFFF00: Hex C0A80A00, Dec −1062729216, Bin 1100 0000 1010 1000 0000 1010 0000 0000](../assets/shots/prog-subnet.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The network address C0A80A00, that is 192.168.10.0.</figcaption>
</figure>

The decimal value is negative because the top bit is 1 and the number is read as signed. The hex and binary are what matter here: C0.A8.0A.00 is 192.168.10.0.

## The Bits tab

The Bits tab shows the 32 bits as a grid, four rows of eight, from bit 31 at the top left to bit 0 at the bottom right; the numbers at the left are the top bit of each row. Move with the arrow keys and press ++k-ok++ to flip the selected bit. The bottom line shows the selected bit and the value.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/prog-bits-poster.webp" aria-label="Animation: on the Bits tab, starting from 0, OK sets bits 0, 2, 3 and 5 one at a time and the value at the bottom goes 1, 5, 13, 45; then the Calc tab shows 45 as Hex 2D and Bin 0010 1101"><source src="../assets/video/prog-bits.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/prog-bits-poster.webp" alt="Animation: on the Bits tab, starting from 0, OK sets bits 0, 2, 3 and 5 one at a time and the value at the bottom goes 1, 5, 13, 45; then the Calc tab shows 45 as Hex 2D and Bin 0010 1101" width="720" height="474" loading="lazy">
<figcaption markdown="span">Building 45 = 0010 1101 bit by bit.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Bits tab with bits 0, 2, 3 and 5 set; bit 5 = 1, value 45](../assets/shots/prog-bits.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Bits 5, 3, 2 and 0 set …</figcaption>
</figure>
<figure class="shot" markdown>
![Calc tab: 45, Dec 45, Hex 2D, Oct 55, Bin 0010 1101](../assets/shots/prog-45.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">… make 32 + 8 + 4 + 1 = 45.</figcaption>
</figure>
</div>

## Tips

- Values run from −2147483648 to 2147483647 (hex 80000000 to 7FFFFFFF). A sum or product outside that range gives **Can't calculate**: 7FFFFFFF + 1 does not wrap round.
- Division gives a whole number, rounded towards zero: 7 ÷ 2 = 3 and −7 ÷ 2 = −3.
- Pressing a logic operator or a number prefix again replaces the last one, so a slip is fixed with the right key. Pressing **Neg** or **Not** again straight away removes it.
- For fractions, decimals and roots, use the [Calculator](calculator.md).
