---
title: "Sequences and series: recurrence relations, tables and cobweb graphs"
description: How to use Riemann's Sequences tool: general-term and recursive sequences, up to three linked sequences, tables with running sums, graphs of terms and sums, and step-by-step web (cobweb) graphs.
---

# Sequences

Sequences works with sequences defined by a formula for the n-th term, or by a recurrence relation that gives each term from the ones before. It makes a table of terms and their running sums and draws them, including a step-by-step web (cobweb) graph. Open it with {{HOME}} {{6}}. Screenshots on this page use the **Ivory** finish.

There are three tabs: **Define**, **Table** and **Graph**; switch with {{TABL}} {{TABR}}. {{=}} on Define shows the table, and {{=}} on Table goes back.

## Choose a type

On the Define tab, {{TOOLS}} opens **Type**:

@shot seq-type | The Type menu: 1 aₙ = f(n), 2 aₙ₊₁ from aₙ, 3 aₙ₊₂ from aₙ, aₙ₊₁, 4 Add sequence, 5 Remove last sequence, 6 aₙ: switch off | {{TOOLS}} on the Define tab.

| Type | Means | Example |
|---|---|---|
| aₙ = f(n) | a formula for the n-th term | $a_n = 3n - 1$ |
| aₙ₊₁ from aₙ | each term from the one before, with a first term a₁ | $a_{n+1} = 1.05a_n$, $a_1 = 200$ |
| aₙ₊₂ from aₙ, aₙ₊₁ | each term from the two before, with a₁ and a₂ | $a_{n+2} = a_{n+1} + a_n$ |

**Add sequence** adds a second sequence bₙ and then a third, cₙ, of the same type; their formulas can use each other's terms. Choosing a type with the cursor on the **Type** line sets it for every sequence; with the cursor on a sequence's own lines it sets just that one, so you can mix them: for example aₙ = 2n with bₙ₊₁ = bₙ + aₙ. The Type line then reads *mixed*. **Remove last sequence** removes the last one, and the last item switches the selected sequence off (it stays defined but leaves the table and graph).

## Type the formulas

Select a line with {{UP}} {{DOWN}} and start typing; a box opens. In a formula:

- {{x}} types **n**;
- {{ALPHA x}} (A) types **aₙ** and {{ALPHA FRAC}} (B) types **aₙ₊₁**;
- {{ALPHA SQRT}} (C) and {{ALPHA POW}} (D) type bₙ and bₙ₊₁; {{ALPHA SQ}} (E) and {{ALPHA EXP}} (F) type cₙ and cₙ₊₁.

The hint line at the bottom of the screen lists the keys for the current type. Press {{=}} to store the line. After a number line (a first term, **n from** or **n to**) the selection moves to the next line, so you can type them one after another.

## Example: an arithmetic series

Find the sum of the first 20 terms of $a_n = 3n - 1$.

1. {{TOOLS}} {{1}} chooses **aₙ = f(n)**.
2. On the formula line type {{3}} {{x}} {{−}} {{1}} {{=}}.
3. Select **n to** and type {{20}} {{=}}.

@row
@shot seq-general-prompt | Typing the formula: a box titled aₙ= with the hint [x] n holds 3n−1 | Typing $a_n = 3n - 1$; {{x}} types n.
@shot seq-general | Define tab: Type aₙ = f(n), aₙ = 3n − 1, n from 1, n to 20 | The definition.
@endrow

4. Press {{=}} for the table. It has a column for n, one for the terms and one for the running sum Σaₙ. Move down to n = 20 with {{DOWN}}; the selected value shows in full at the bottom.

@shot seq-general-table | Table rows n = 14 to 20: a₂₀ = 59 and Σa₂₀ = 610 | The 20th term is 59 and the sum of the first 20 terms is 610.

Check with the formula for an arithmetic series: $S_{20}=\frac{20}{2}(2+59)=610$.

On the Table tab, {{TOOLS}} turns the **Σ columns** on or off.

## Example: the Fibonacci sequence

Choose **aₙ₊₂ from aₙ, aₙ₊₁** ({{TOOLS}} {{3}}), and type the formula {{ALPHA FRAC}} {{+}} {{ALPHA x}} {{=}}, that is $a_{n+2} = a_{n+1} + a_n$, with a₁ = 1 and a₂ = 1.

@row
@shot seq-fib-define | aₙ₊₂ = aₙ₊₁ + aₙ, a₁ = 1, a₂ = 1, n from 1 to 20 | The Fibonacci recurrence.
@shot seq-fib-table | Table rows n = 14 to 20: a₂₀ = 6765 and Σa₂₀ = 17710 | $F_{20} = 6765$, and the first 20 terms add up to 17710.
@endrow

The sum is one less than $F_{22} = 17711$, an identity you can prove by induction.

## Graphs

The Graph tab draws the sequences. {{TOOLS}} on it chooses what to draw:

@shot seq-graph-menu | The Graph menu: Terms aₙ against n, Sums Σaₙ against n, Web graph aₙ₊₁ = f(aₙ), Phase bₙ against aₙ, Help: Sequences | {{TOOLS}} on the Graph tab.

- **Terms aₙ against n** plots the terms as points joined by lines; {{UP}} {{DOWN}} move along them and the value shows at the bottom.
- **Sums Σaₙ against n** plots the running sums.
- **Web graph** (for aₙ₊₁ from aₙ) draws $y = f(x)$ and $y = x$, then the cobweb one step for each {{OK}}. It starts from the term at **n from** on the Define tab (a₁ unless you change it).
- **Phase bₙ against aₙ** (with two sequences) plots each pair (aₙ, bₙ) as a point, joined in order of n: the path of linked sequences such as predator and prey populations.

### Example: a web graph

Does $x_{n+1} = \cos x_n$ with $x_1 = 1$ converge, and to what? Use radians. Choose **aₙ₊₁ from aₙ** ({{TOOLS}} {{2}}), type the formula {{cos}} {{ALPHA x}} {{)}} {{=}} and a₁ = {{1}}. On the Graph tab choose {{TOOLS}} {{3}} (Web graph), then press {{OK}} to draw each step.

@video seq-web | Animation: the web graph of aₙ₊₁ = cos(aₙ) from a₁ = 1. Each OK adds a vertical step to the cosine curve and a horizontal step to the line y = x, spiralling in to the crossing point; the heading says it converges to 0.7390851332 | Each {{OK}} adds one step of the cobweb, spiralling in to the fixed point.

@row
@shot seq-web-step3 | Web graph after 3 steps: a = 0.6542897905; the heading reads converges to 0.7390851332 | After 3 steps.
@shot seq-web-step10 | Web graph after 10 steps: a = 0.7442373549 | After 10 steps.
@endrow

The cobweb spirals in, so the iteration converges, to the root of $x = \cos x$, 0.7390851332. A spiral means the gradient of $f$ at the root is negative; a staircase means it is positive. You can confirm the root in [Equations](equations.md) › Solver with $x = \cos x$.

## Linked sequences

Two or three sequences can be defined together, each using the others' terms. For example, a university has two campuses. Each year 10% of the students at campus A move to campus B and 20% of those at B move to A. If A starts with 600 students and B with 900, what happens in the long run?

$$a_{n+1} = 0.9a_n + 0.2b_n, \qquad b_{n+1} = 0.1a_n + 0.8b_n$$

Choose **aₙ₊₁ from aₙ**, then **Add sequence** ({{TOOLS}} {{4}}). Type the two formulas ({{ALPHA SQRT}} is bₙ) and the first terms a₁ = 600 and b₁ = 900.

@shot seq-linked-define | aₙ₊₁ = 0.9aₙ + 0.2bₙ, a₁ = 600, bₙ₊₁ = 0.1aₙ + 0.8bₙ, b₁ = 900, n from 1 to 20 | Two linked recurrences.

@row
@shot seq-linked-table | Table rows n = 14 to 20 for aₙ, bₙ, Σaₙ, Σbₙ: a₂₀ = 999.5440442, b₂₀ = 500.4559558 | By year 20, A has about 1000 students and B about 500.
@shot seq-linked-graph | Graph of aₙ (blue) rising from 600 towards 1000 and bₙ (red) falling from 900 towards 500 | Terms against n.
@endrow

The total stays 1500, and the numbers settle at 1000 and 500, where $a = 0.9a + 0.2b$, that is $a = 2b$. This is the steady state of a Markov chain, which you can also find as an eigenvector in the [Calculator](calculator.md#matrices-and-vectors).

## Tips

- If the table shows an error, check that **n from** is not more than **n to**, and that the formula uses only the terms its type allows (aₙ₊₁ is not allowed in aₙ = f(n)).
- For a recurrence that blows up, reduce **n to** to see the first terms.
- Savings and loan balances are two-term sequences: $a_{n+1} = 1.004a_n - 250$ is a balance with 0.4% interest a month and £250 repaid each month. The [Finance](finance.md) tool solves such problems directly.
