---
title: Reference — periodic table and physical constants
description: Riemann's Reference tool: a periodic table with atomic number, mass, period, group and category for every element, and a list of physical constants, each of which can be sent to the Calculator for molar masses and physics calculations.
---

# Reference

Reference has the periodic table of the elements and a list of physical constants. Any atomic mass or constant can be put straight into the Calculator's **Ans**, so you never need to copy digits by hand. Open it from page 2 of Home: {{HOME}} {{,}} (badge G). Screenshots on this page use the **Graphite** finish.

There are two tabs, **Elements** and **Constants**; switch with {{TABL}} {{TABR}}.

## Elements

The Elements tab shows the periodic table, with the lanthanides and actinides in the two rows underneath. Move with the arrow keys; the line at the bottom shows the selected element's atomic number, symbol, name and atomic mass.

@shot ref-table | The periodic table with Fe selected; the bottom line reads 26 Fe Iron 55.845 | The Elements tab.

{{OK}} opens the element's facts: atomic number, atomic mass, period, group and category. Item 6, **Insert mass into Calculator**, puts the atomic mass in Ans; the bottom line confirms it.

@row
@shot ref-iron | Fe — Iron: atomic number 26, atomic mass 55.845, period 4, group 8, category Transition metal, Insert mass into Calculator | {{OK}} on an element.
@shot ref-sulfur | S — Sulfur: atomic number 16, atomic mass 32.06, period 3, group 16, category Nonmetal | Sulfur.
@endrow

### Example: the molar mass of sulfuric acid

Find the molar mass of H₂SO₄.

1. On H, press {{OK}} {{6}}: Ans = 1.008. In the Calculator ({{HOME}} {{1}}), store twice it in A: {{2}} {{ALPHA =}} {{SHIFT x}} {{ALPHA x}} {{=}}.
2. Back in Reference ({{HOME}} {{,}}), select S and press {{OK}} {{6}}. In the Calculator, {{ALPHA =}} {{SHIFT x}} {{ALPHA FRAC}} {{=}} stores it in B.
3. Select O and press {{OK}} {{6}}. In the Calculator, {{4}} {{ALPHA =}} {{+}} {{ALPHA x}} {{+}} {{ALPHA FRAC}} {{=}}.

@shot ref-molar | Calculator: 2Ans→A = 2.016, Ans→B = 32.06, 4Ans+A+B = 98.072 | $M(\text{H}_2\text{SO}_4) = 2(1.008) + 32.06 + 4(15.999) = 98.072$ g/mol.

So 49.0 g of sulfuric acid is $\frac{49.0}{98.072} = 0.500$ mol.

Reference remembers the selected element, so going back and forth between the tools is quick.

## Constants

The Constants tab lists 22 physical constants with their values and units (CODATA 2018 values): the speed of light c, the Planck constant h and ħ, the elementary charge e, the Avogadro constant N<sub>A</sub>, the Boltzmann constant k, the molar gas constant R, the Faraday constant F, the gravitational constant G, standard gravity g, the electron, proton and neutron masses, the atomic mass constant u, ε₀, μ₀, the Stefan–Boltzmann constant σ, the Rydberg constant R∞, the Bohr radius a₀, the molar volume of an ideal gas, the standard atmosphere and 0 °C in kelvin.

The bottom line gives the selected constant's full name. {{OK}} inserts it into the Calculator's Ans.

@row
@shot ref-constants | Constants: c 299792458 m/s, h 6.62607015E−34 J·s, ħ 1.054571817E−34 J·s, e 1.602176634E−19 C, NA 6.02214076E23 1/mol, k 1.380649E−23 J/K, R 8.314462618 J/(mol·K) | The first constants.
@shot ref-constant-e | e selected; the bottom line reads Elementary charge [OK] insert | The bottom line names the constant.
@endrow

### Example: the energy of a photon

What is the energy of a photon of green light, wavelength 500 nm, in joules and in electronvolts? Use $E = \frac{hc}{\lambda}$.

1. On **h**, press {{OK}}; in the Calculator store it: {{ALPHA =}} {{SHIFT x}} {{ALPHA sin}} {{=}} (→ H).
2. On **c**, press {{OK}}; in the Calculator type H × Ans ÷ (500×10⁻⁹) and store it in E: {{ALPHA sin}} {{ALPHA =}} {{÷}} {{(}} {{500}} {{×10}} {{−}} {{9}} {{RIGHT}} {{)}} {{SHIFT x}} {{ALPHA SQ}} {{=}}.
3. On **e**, press {{OK}}; in the Calculator, {{ALPHA SQ}} {{÷}} {{ALPHA =}} {{=}} converts to electronvolts.

@shot ref-photon | Ans→H = 6.62607015×10⁻³⁴; HAns÷(500×10⁻⁹)→E = 3.972891714×10⁻¹⁹; E÷Ans = 2.479683969 | $E = 3.97\times10^{-19}$ J $= 2.48$ eV.
