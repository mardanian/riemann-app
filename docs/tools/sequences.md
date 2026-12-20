---
title: "Sequences and series: recurrence relations, tables and cobweb graphs"
description: "How to use Riemann's Sequences tool: general-term and recursive sequences, up to three linked sequences, tables with running sums, graphs of terms and sums, and step-by-step web (cobweb) graphs."
---

# Sequences

Sequences works with sequences defined by a formula for the n-th term, or by a recurrence relation that gives each term from the ones before. It makes a table of terms and their running sums and draws them, including a step-by-step web (cobweb) graph. Open it with ++k-home++ ++k-6++. Screenshots on this page use the **Ivory** finish.

There are three tabs: **Define**, **Table** and **Graph**; switch with ++k-tabl++ ++k-tabr++. ++k-exe++ on Define shows the table, and ++k-exe++ on Table goes back.

## Choose a type

On the Define tab, ++k-tools++ opens **Type**:

<figure class="shot" markdown>
![The Type menu: 1 aₙ = f(n), 2 aₙ₊₁ from aₙ, 3 aₙ₊₂ from aₙ, aₙ₊₁, 4 Add sequence, 5 Remove last sequence, 6 aₙ: switch off](../assets/shots/seq-type.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Define tab.</figcaption>
</figure>

| Type | Means | Example |
|---|---|---|
| aₙ = f(n) | a formula for the n-th term | $a_n = 3n - 1$ |
| aₙ₊₁ from aₙ | each term from the one before, with a first term a₁ | $a_{n+1} = 1.05a_n$, $a_1 = 200$ |
| aₙ₊₂ from aₙ, aₙ₊₁ | each term from the two before, with a₁ and a₂ | $a_{n+2} = a_{n+1} + a_n$ |

**Add sequence** adds a second sequence bₙ and then a third, cₙ, of the same type; their formulas can use each other's terms. Choosing a type with the cursor on the **Type** line sets it for every sequence; with the cursor on a sequence's own lines it sets just that one, so you can mix them: for example aₙ = 2n with bₙ₊₁ = bₙ + aₙ. The Type line then reads *mixed*. **Remove last sequence** removes the last one, and the last item switches the selected sequence off (it stays defined but leaves the table and graph).

## Type the formulas

Select a line with ++k-up++ ++k-down++ and start typing; a box opens. In a formula:

- ++k-x++ types **n**;
- ++k-alpha+k-x++ (A) types **aₙ** and ++k-alpha+k-frac++ (B) types **aₙ₊₁**;
- ++k-alpha+k-sqrt++ (C) and ++k-alpha+k-pow++ (D) type bₙ and bₙ₊₁; ++k-alpha+k-sq++ (E) and ++k-alpha+k-exp++ (F) type cₙ and cₙ₊₁.

The hint line at the bottom of the screen lists the keys for the current type. Press ++k-exe++ to store the line. After a number line (a first term, **n from** or **n to**) the selection moves to the next line, so you can type them one after another.

## Example: an arithmetic series

Find the sum of the first 20 terms of $a_n = 3n - 1$.

1. ++k-tools++ ++k-1++ chooses **aₙ = f(n)**.
2. On the formula line type ++k-3++ ++k-x++ ++k-sub++ ++k-1++ ++k-exe++.
3. Select **n to** and type ++k-2+k-0++ ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Typing the formula: a box titled aₙ= with the hint [x] n holds 3n−1](../assets/shots/seq-general-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Typing $a_n = 3n - 1$; <span class="keys"><kbd class="key-k-x">x</kbd></span> types n.</figcaption>
</figure>
<figure class="shot" markdown>
![Define tab: Type aₙ = f(n), aₙ = 3n − 1, n from 1, n to 20](../assets/shots/seq-general.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The definition.</figcaption>
</figure>
</div>

4. Press ++k-exe++ for the table. It has a column for n, one for the terms and one for the running sum Σaₙ. Move down to n = 20 with ++k-down++; the selected value shows in full at the bottom.

<figure class="shot" markdown>
![Table rows n = 14 to 20: a₂₀ = 59 and Σa₂₀ = 610](../assets/shots/seq-general-table.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The 20th term is 59 and the sum of the first 20 terms is 610.</figcaption>
</figure>

Check with the formula for an arithmetic series: $S_{20}=\frac{20}{2}(2+59)=610$.

On the Table tab, ++k-tools++ turns the **Σ columns** on or off.

## Example: the Fibonacci sequence

Choose **aₙ₊₂ from aₙ, aₙ₊₁** (++k-tools++ ++k-3++), and type the formula ++k-alpha+k-frac++ ++k-add++ ++k-alpha+k-x++ ++k-exe++, that is $a_{n+2} = a_{n+1} + a_n$, with a₁ = 1 and a₂ = 1.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![aₙ₊₂ = aₙ₊₁ + aₙ, a₁ = 1, a₂ = 1, n from 1 to 20](../assets/shots/seq-fib-define.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Fibonacci recurrence.</figcaption>
</figure>
<figure class="shot" markdown>
![Table rows n = 14 to 20: a₂₀ = 6765 and Σa₂₀ = 17710](../assets/shots/seq-fib-table.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$F_{20} = 6765$, and the first 20 terms add up to 17710.</figcaption>
</figure>
</div>

The sum is one less than $F_{22} = 17711$, an identity you can prove by induction.

## Graphs

The Graph tab draws the sequences. ++k-tools++ on it chooses what to draw:

<figure class="shot" markdown>
![The Graph menu: Terms aₙ against n, Sums Σaₙ against n, Web graph aₙ₊₁ = f(aₙ), Phase bₙ against aₙ, Help: Sequences](../assets/shots/seq-graph-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Graph tab.</figcaption>
</figure>

- **Terms aₙ against n** plots the terms as points joined by lines; ++k-up++ ++k-down++ move along them and the value shows at the bottom.
- **Sums Σaₙ against n** plots the running sums.
- **Web graph** (for aₙ₊₁ from aₙ) draws $y = f(x)$ and $y = x$, then the cobweb one step for each ++k-ok++. It starts from the term at **n from** on the Define tab (a₁ unless you change it).
- **Phase bₙ against aₙ** (with two sequences) plots each pair (aₙ, bₙ) as a point, joined in order of n: the path of linked sequences such as predator and prey populations.

### Example: a web graph

Does $x_{n+1} = \cos x_n$ with $x_1 = 1$ converge, and to what? Use radians. Choose **aₙ₊₁ from aₙ** (++k-tools++ ++k-2++), type the formula ++k-cos++ ++k-alpha+k-x++ ++k-rp++ ++k-exe++ and a₁ = ++k-1++. On the Graph tab choose ++k-tools++ ++k-3++ (Web graph), then press ++k-ok++ to draw each step.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/seq-web-poster.webp" aria-label="Animation: the web graph of aₙ₊₁ = cos(aₙ) from a₁ = 1. Each OK adds a vertical step to the cosine curve and a horizontal step to the line y = x, spiralling in to the crossing point; the heading says it converges to 0.7390851332"><source src="../assets/video/seq-web.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/seq-web-poster.webp" alt="Animation: the web graph of aₙ₊₁ = cos(aₙ) from a₁ = 1. Each OK adds a vertical step to the cosine curve and a horizontal step to the line y = x, spiralling in to the crossing point; the heading says it converges to 0.7390851332" width="720" height="474" loading="lazy">
<figcaption markdown="span">Each <span class="keys"><kbd class="key-k-ok">OK</kbd></span> adds one step of the cobweb, spiralling in to the fixed point.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Web graph after 3 steps: a = 0.6542897905; the heading reads converges to 0.7390851332](../assets/shots/seq-web-step3.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">After 3 steps.</figcaption>
</figure>
<figure class="shot" markdown>
![Web graph after 10 steps: a = 0.7442373549](../assets/shots/seq-web-step10.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">After 10 steps.</figcaption>
</figure>
</div>

The cobweb spirals in, so the iteration converges, to the root of $x = \cos x$, 0.7390851332. A spiral means the gradient of $f$ at the root is negative; a staircase means it is positive. You can confirm the root in [Equations](equations.md) › Solver with $x = \cos x$.

## Linked sequences

Two or three sequences can be defined together, each using the others' terms. For example, a university has two campuses. Each year 10% of the students at campus A move to campus B and 20% of those at B move to A. If A starts with 600 students and B with 900, what happens in the long run?

$$a_{n+1} = 0.9a_n + 0.2b_n, \qquad b_{n+1} = 0.1a_n + 0.8b_n$$

Choose **aₙ₊₁ from aₙ**, then **Add sequence** (++k-tools++ ++k-4++). Type the two formulas (++k-alpha+k-sqrt++ is bₙ) and the first terms a₁ = 600 and b₁ = 900.

<figure class="shot" markdown>
![aₙ₊₁ = 0.9aₙ + 0.2bₙ, a₁ = 600, bₙ₊₁ = 0.1aₙ + 0.8bₙ, b₁ = 900, n from 1 to 20](../assets/shots/seq-linked-define.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Two linked recurrences.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Table rows n = 14 to 20 for aₙ, bₙ, Σaₙ, Σbₙ: a₂₀ = 999.5440442, b₂₀ = 500.4559558](../assets/shots/seq-linked-table.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">By year 20, A has about 1000 students and B about 500.</figcaption>
</figure>
<figure class="shot" markdown>
![Graph of aₙ (blue) rising from 600 towards 1000 and bₙ (red) falling from 900 towards 500](../assets/shots/seq-linked-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Terms against n.</figcaption>
</figure>
</div>

The total stays 1500, and the numbers settle at 1000 and 500, where $a = 0.9a + 0.2b$, that is $a = 2b$. This is the steady state of a Markov chain, which you can also find as an eigenvector in the [Calculator](calculator.md#matrices-and-vectors).

## Tips

- If the table shows an error, check that **n from** is not more than **n to**, and that the formula uses only the terms its type allows (aₙ₊₁ is not allowed in aₙ = f(n)).
- For a recurrence that blows up, reduce **n to** to see the first terms.
- Savings and loan balances are two-term sequences: $a_{n+1} = 1.004a_n - 250$ is a balance with 0.4% interest a month and £250 repaid each month. The [Finance](finance.md) tool solves such problems directly.
