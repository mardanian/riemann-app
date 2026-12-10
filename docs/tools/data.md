---
title: "Data — variables, lists, matrices and functions"
description: "Riemann's Data tool shows everything stored in the calculator's memory, the variables A–Z, lists, matrices, vectors and graph functions, and lets you edit variables and delete what you no longer need."
---

# Data

Data is a browser for the calculator's memory: every variable, list, matrix, vector and graph function that is stored, in one place. Use it to check a value, change it, or tidy up before a new topic. Open it from page 2 of Home: ++k-home++ ++k-sin++ (badge H), or select **Data** and press ++k-ok++. Screenshots on this page use the **Ivory** finish.

Data has four tabs, **Variables**, **Lists**, **Matrices** and **Functions**; switch with ++k-tabl++ ++k-tabr++. Move with ++k-up++ ++k-down++ (++k-pgup++ ++k-pgdn++ jump six rows). The line at the bottom says what ++k-ok++ and ++k-del++ do on the current tab. ++k-back++ returns to Home.

## Variables

The Variables tab lists every letter that holds a value (A–Z, r and θ) and **Ans**, the last answer.

<figure class="shot" markdown>
![Data, Variables tab: A = 0.5, B = −1, G = 9.81 and Ans = 2×2 (a matrix)](../assets/shots/data-vars.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Variables tab. Ans here is a 2×2 matrix.</figcaption>
</figure>

To change a variable, select it and press ++k-ok++ (or just start typing a number). A box opens with the current value selected: type the new value (it can be a calculation) to replace it, and press ++k-exe++. Press ++k-left++ or ++k-right++ first if you would rather edit the old value. Here G is changed from 9.81 to the standard value of g, 9.80665 m s⁻²:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![An input box titled G = holding the current value as the fraction 981/100, selected](../assets/shots/data-edit.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span> on G opens a box with its value selected (9.81 is shown in its exact form, 981/100).</figcaption>
</figure>
<figure class="shot" markdown>
![The Variables tab with G now 9.80665](../assets/shots/data-edited.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-9">9</kbd><kbd class="key-k-dot">.</kbd><kbd class="key-k-8">8</kbd><kbd class="key-k-0">0</kbd><kbd class="key-k-6">6</kbd><kbd class="key-k-6">6</kbd><kbd class="key-k-5">5</kbd></span> <span class="keys"><kbd class="key-k-exe">=</kbd></span> stores the new value.</figcaption>
</figure>
</div>

Ans cannot be edited here; it changes with each calculation.

## Lists, matrices and functions

The **Lists** tab shows List 1 to List 26 and List Ans with their sizes; the **Matrices** tab shows Mat A–Z, Vct A–Z and Mat Ans with their sizes; the **Functions** tab shows the functions y1–y20 from [Graphs](graphs.md). Each row starts with the first few values.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Lists tab: List 1 (5) 72, 85, 64, …; List Ans (5) 72, 85, 64, …](../assets/shots/data-lists.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Lists tab.</figcaption>
</figure>
<figure class="shot" markdown>
![Matrices tab: Mat A 2×2 1, 2, 3, …; Mat Ans 2×2 1, 2, 3, …](../assets/shots/data-mats.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Matrices tab.</figcaption>
</figure>
</div>

++k-ok++ on a list, matrix or function opens a menu with all its values, one per line, and **Delete** at the end.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The List 1 menu: 1:72, 2:85, 3:64, 4:90, 5:78, 6:Delete](../assets/shots/data-list-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span> on List 1 shows its items.</figcaption>
</figure>
<figure class="shot" markdown>
![Functions tab: y1 = Ax² + B](../assets/shots/data-funcs.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Functions tab.</figcaption>
</figure>
</div>

To change the items of a list or matrix, use the tool that made them: [Statistics](statistics.md) or [Spreadsheet](spreadsheet.md) for lists, the [Calculator](calculator.md#matrices-and-vectors) for matrices and vectors, and [Graphs](graphs.md) for functions.

## Deleting

- ++k-del++ on any row asks **Delete …?**; choose **Delete** (++k-1++) or **Cancel** (++k-2++).
- ++k-tools++ › **Delete all in this tab…** deletes every entry on the current tab, after asking.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The dialog Delete y1? with Delete and Cancel](../assets/shots/data-delete.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-del">DEL</kbd></span> asks before deleting.</figcaption>
</figure>
<figure class="shot" markdown>
![The Data menu: Delete all in this tab…](../assets/shots/data-tools.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span>: delete everything on this tab.</figcaption>
</figure>
</div>

Deleted something by mistake? ++k-undo++ brings it back. To clear the whole memory at once (history, variables, lists and matrices), use ++k-shift+k-ac++ › **Everything** in the [Calculator](calculator.md#history-undo-and-clearing).

!!! tip "Start each topic clean"
    Old values in A, B or List 1 can quietly change a later answer. A quick look at Data before a new exercise, or an exam-style practice paper, avoids surprises.
