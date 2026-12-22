---
title: "Computer keyboard shortcuts in Riemann"
description: "Every keyboard shortcut in Riemann on a computer or a tablet with a keyboard: typing functions by name, storing with ->, switching tools, SHIFT and ALPHA with the mouse, the Spreadsheet, Python and the --tool start option."
---

# Computer keyboard

On a computer, or a tablet with a keyboard attached, you can use Riemann without touching the keys on the screen. A key on the screen lights up when you type it, so you can see which one it was.

**Ctrl** and **⌘** do the same thing here: use whichever your keyboard has.

## See the shortcuts on the keys

Hold **⌘** (on a Mac or iPad) or **Ctrl** for half a second. The app dims, and each key shows what presses it on your keyboard. Let go, and the labels disappear.

<figure class="shot" markdown>
![The Calculator, dimmed, with a yellow label on its keys: ⌘0 to ⌘9 on the tools, Tab and Page Up beside the d-pad, ⌘K on CATALOG, ⌘T on TOOLS, Esc on AC and Enter on =](../assets/shots/keyboard-hints.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">Holding ⌘ on a Mac.</figcaption>
</figure>

Keys that type themselves, such as the digits, + and the brackets, have no label.

## Anywhere

| Keys | What it does |
|---|---|
| Ctrl+Tab, Ctrl+⇧Tab | the next tool, the one before |
| Ctrl+1 to Ctrl+9 | the first nine tools on Home: 1 is Calculator, 2 Graphs, 5 Spreadsheet |
| Ctrl+/ | Help for the tool you are in |
| Ctrl+, | Settings |

On a Mac, the menu bar has all of this too, each item with its shortcut:

- **File**: in the Spreadsheet and Python, new, open, import and export; in Python also **Run** and **Stop**.
- **Edit**: undo, redo, cut, copy and paste.
- **View**: the finish, the display style, and the keypad beside or below the display.
- **Tools**: every tool, and the ++k-tools++ and ++k-catalog++ menus.
- **Help**: the page about the tool you are in, this page, and the whole guide.

## Calculator keys

These work in every tool that has the calculator's keys. The Spreadsheet and Python have some of their own, below.

| Keys | What it does |
|---|---|
| Enter or = | ++k-exe++ |
| ⇧Enter | the decimal answer, ++k-shift+k-exe++ |
| Esc | ++k-ac++ |
| Backspace | ++k-del++ |
| Arrow keys, Space | the d-pad and ++k-ok++ |
| ⇧↑ | the History, in the Calculator |
| Tab, ⇧Tab | the next tab, the one before |
| Page Up, Page Down | a page up or down |
| Ctrl+Z, Ctrl+Y | undo, redo (Ctrl+⇧Z also redoes) |
| Ctrl+C | in the Calculator, copies the highlighted line, or the last answer; a click highlights a line |
| Ctrl+V | in the Calculator, pastes a number or a calculation, from any app |
| Ctrl+D | ++k-sd++: exact or decimal |
| Ctrl+K | ++k-catalog++ |
| Ctrl+T | ++k-tools++ |

**With the mouse**, hold ⇧ while you click a key on the screen for its ++k-shift++ meaning, or Alt (Option on a Mac) for its ++k-alpha++ letter. Click a line of the Calculator with the right button to copy its answer or its calculation.

## Typing maths

Type functions by name, in small letters. The name turns into the function when you type what follows it.

| Type | For |
|---|---|
| `sqrt(2)` | √2 |
| `sin(x)`, `ln(x)`, `abs(x)` | the function; the other functions work the same way |
| `pi`, `e` | π and Euler's number |
| `ans` | the last answer |
| `x^2` | a power; a closing bracket or → leaves it |
| `*` and `/` | × and ÷ |
| `2e5` | 2×10⁵ |
| `3->a` | stores 3 in A |
| `A` to `Z` | the variables; small letters that make no name are variables too |

## Spreadsheet

| Keys | What it does |
|---|---|
| Any letter, digit or = | starts typing in the cell, replacing what it held |
| Enter or F2 | edits what the cell holds |
| Enter, ⇧Enter while typing | confirms and moves down, or up |
| Tab, ⇧Tab | confirms and moves right, or left |
| Arrow keys | confirm and move; in a formula, after =, (, a comma or an operator, they point at a cell |
| ⇧ and the arrow keys | select a range, or point at one in a formula |
| ⇧ and a click | selects up to that cell |
| Ctrl+C, Ctrl+X, Ctrl+V | copy, cut and paste the selected cells, here or to and from another spreadsheet |
| Delete | empties the cell, or every cell selected |
| Esc | drops what you typed, or cancels the range |
| Ctrl+\ | hides the keypad, or brings it back; so does **Hide keypad** above the sheet |

## Python

| Keys | What it does |
|---|---|
| F5 | runs the file |
| Ctrl+C | stops a running program |
| Ctrl+L | clears the Shell; what you are typing stays |
| Tab, ⇧Tab | indents, or takes the indent back; every selected line at once |

## Help

The arrow keys, Page Up, Page Down, Space, Home and End scroll the page. Esc goes back.

## Starting with a tool

Riemann opens where you left off. **Settings › [Start With](../tools/settings.md#start-with)** can make it always open Home or one tool.

On Linux, a shortcut or a command can also choose the tool for one launch: add `--tool=` and its name, such as `--tool=spreadsheet` or `--tool=3d-graphs`. `--help` lists the names.
