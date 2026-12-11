---
title: Data — variables, lists, matrices and functions
description: Riemann's Data tool shows everything stored in the calculator's memory, the variables A–Z, lists, matrices, vectors and graph functions, and lets you edit variables and delete what you no longer need.
---

# Data

Data is a browser for the calculator's memory: every variable, list, matrix, vector and graph function that is stored, in one place. Use it to check a value, change it, or tidy up before a new topic. Open it from page 2 of Home: {{HOME}} {{sin}} (badge H), or select **Data** and press {{OK}}. Screenshots on this page use the **Ivory** finish.

Data has four tabs, **Variables**, **Lists**, **Matrices** and **Functions**; switch with {{TABL}} {{TABR}}. Move with {{UP}} {{DOWN}} ({{PGUP}} {{PGDN}} jump six rows). The line at the bottom says what {{OK}} and {{DEL}} do on the current tab. {{BACK}} returns to Home.

## Variables

The Variables tab lists every letter that holds a value (A–Z, r and θ) and **Ans**, the last answer.

@shot data-vars | Data, Variables tab: A = 0.5, B = −1, G = 9.81 and Ans = 2×2 (a matrix) | The Variables tab. Ans here is a 2×2 matrix.

To change a variable, select it and press {{OK}} (or just start typing a number). A box opens with the current value selected: type the new value (it can be a calculation) to replace it, and press {{=}}. Press {{LEFT}} or {{RIGHT}} first if you would rather edit the old value. Here G is changed from 9.81 to the standard value of g, 9.80665 m s⁻²:

@row
@shot data-edit | An input box titled G = holding the current value as the fraction 981/100, selected | {{OK}} on G opens a box with its value selected (9.81 is shown in its exact form, 981/100).
@shot data-edited | The Variables tab with G now 9.80665 | {{9.80665}} {{=}} stores the new value.
@endrow

Ans cannot be edited here; it changes with each calculation.

## Lists, matrices and functions

The **Lists** tab shows List 1 to List 26 and List Ans with their sizes; the **Matrices** tab shows Mat A–Z, Vct A–Z and Mat Ans with their sizes; the **Functions** tab shows the functions y1–y20 from [Graphs](graphs.md). Each row starts with the first few values.

@row
@shot data-lists | Lists tab: List 1 (5) 72, 85, 64, …; List Ans (5) 72, 85, 64, … | The Lists tab.
@shot data-mats | Matrices tab: Mat A 2×2 1, 2, 3, …; Mat Ans 2×2 1, 2, 3, … | The Matrices tab.
@endrow

{{OK}} on a list, matrix or function opens a menu with all its values, one per line, and **Delete** at the end.

@row
@shot data-list-menu | The List 1 menu: 1:72, 2:85, 3:64, 4:90, 5:78, 6:Delete | {{OK}} on List 1 shows its items.
@shot data-funcs | Functions tab: y1 = Ax² + B | The Functions tab.
@endrow

To change the items of a list or matrix, use the tool that made them: [Statistics](statistics.md) or [Spreadsheet](spreadsheet.md) for lists, the [Calculator](calculator.md#matrices-and-vectors) for matrices and vectors, and [Graphs](graphs.md) for functions.

## Deleting

- {{DEL}} on any row asks **Delete …?**; choose **Delete** ({{1}}) or **Cancel** ({{2}}).
- {{TOOLS}} › **Delete all in this tab…** deletes every entry on the current tab, after asking.

@row
@shot data-delete | The dialog Delete y1? with Delete and Cancel | {{DEL}} asks before deleting.
@shot data-tools | The Data menu: Delete all in this tab… | {{TOOLS}}: delete everything on this tab.
@endrow

Deleted something by mistake? {{UNDO}} brings it back. To clear the whole memory at once (history, variables, lists and matrices), use {{SHIFT AC}} › **Everything** in the [Calculator](calculator.md#history-undo-and-clearing).

!!! tip "Start each topic clean"
    Old values in A, B or List 1 can quietly change a later answer. A quick look at Data before a new exercise, or an exam-style practice paper, avoids surprises.
