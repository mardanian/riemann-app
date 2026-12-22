---
title: "Probability simulator: coins, dice, marbles, spinners and cards"
description: Riemann's Probability tool simulates coin tosses, dice with 4 to 20 sides, spinners, card draws, marbles from a bag and random numbers, fair or biased, and compares the counts with the expected numbers: experimental against theoretical probability.
---

# Probability

Probability is a simulation lab: it tosses coins, rolls dice, spins spinners, draws cards or marbles and picks random numbers, as many times as you like, and counts the outcomes. The Results graph puts the counts next to the numbers you would expect, so you can compare experimental and theoretical probability. Open it from page 2 of Home: {{HOME}} {{POW}} (badge D). Screenshots on this page use the **Modern Dark** finish.

There are four tabs, **Setup**, **Run**, **Results** and **Trials**; switch with {{TABL}} {{TABR}}.

## Setup

Select a line with {{UP}} {{DOWN}}. {{OK}} opens its choices or a box to type a value; {{LEFT}} {{RIGHT}} step a value up or down without opening it. {{TOOLS}} chooses the object.

@row
@shot prob-object | The Object menu: Coin, Die, Spinner, Card Draw, Random Numbers, Marbles | {{TOOLS}} on Setup: the object.
@shot prob-setup | Setup: Object Die, Sides 6, Number of objects 2, Bias Fair, Trials 360; the summary reads 2 dice, 360 trials | Two dice, 360 trials.
@endrow

| Object | Settings |
|---|---|
| Coin | number of coins (1–3; with more than one, the count of heads is recorded), bias |
| Die | number of sides (4, 6, 8, 10, 12 or 20), number of dice (1–3; with more than one, the total is recorded), bias |
| Spinner | number of sectors (2–10), bias |
| Card Draw | a deck of 52 or 32 cards, with or without replacement, and up to 8 packs shuffled together |
| Marbles | how many of each colour are in the bag, how many to draw at a time, whether to put each one back, which colour to count |
| Random Numbers | range start and end (0 to 99), and a random seed (0 for none) to repeat the same sequence |

**Trials** is how many tosses, rolls, spins or draws make up the experiment.

## Run

The Run tab shows the last outcome, with every coin or die of the trial drawn. {{=}} does one trial and {{OK}} does several: the hint line reads **[=] roll 1   [OK] roll 10** (or toss, spin, draw, pick), and the number for {{OK}} is set by **Trials per OK** in {{TOOLS}} › **Result graph…**. {{SHIFT =}} runs all the remaining trials at once, as does {{TOOLS}} › **Run all trials**. {{AC}} resets the counts, after asking.

@shot prob-run | Run tab: two dice drawn side by side, with the trial number and the last total and faces | One roll of two dice: both dice, the total and the two faces.

## Results

The Results tab draws a bar for the count of each outcome, with a white line at the count you would expect from the theoretical probability. The bottom line shows the number of trials and the mean outcome.

### Read a bar

{{LEFT}} {{RIGHT}}, or a tap, picks a bar. The bottom line then gives its count, its share of the trials and the share you would expect.

@shot prob-pick | Results for two dice with the bar for 7 highlighted: 7: 65 = 18.1%, expect 16.7% | 65 of 360 rolls were a seven.

### Example: the total of two dice

Roll two fair dice 360 times. Theory says $P(\text{total} = 7) = \frac{6}{36} = \frac16$, so we expect 60 sevens, and 10 each of 2 and 12.

@shot prob-two-dice | Results for 360 rolls of two dice: bars for totals 2 to 12 rising to a peak at 7 and falling again, each with a white line at the expected count; 360 trials, mean 6.961111111 | 360 rolls: the bars follow the triangular shape of the white lines, with random scatter.

The mean of 6.96 is close to the theoretical mean of 7. Run more trials (or reset and run again) to see the bars settle closer to the lines: this is the law of large numbers.

@video prob-roll | Animation: a loaded die is rolled one trial at a time with =, the die face and the Last line changing each time; then SHIFT = runs the rest of the 360 trials and the Results tab shows a tall bar for 6 | Single rolls with {{=}}, then {{SHIFT =}} for the rest, then the Results.

## How many trials are enough?

Roll one fair die 30 times, 300 times and 9000 times. Every face has the same chance, but do the bars look like it?

@row
@shot prob-die-30 | 30 rolls: the counts run from 2 to 7, with 5 expected of each face | 30 rolls: from 2 to 7, where 5 are expected.
@shot prob-die-300 | 300 rolls: the counts run from 42 to 56, with 50 expected | 300 rolls: from 42 to 56, where 50 are expected.
@endrow

@shot prob-die-9000 | 9000 rolls: all six bars are close to the expected 1500; mean 3.484555556 | 9000 rolls: every bar is close to 1500.

With 30 rolls one face came up more than three times as often as another, and the die is fair. Small samples look uneven; it takes many trials for the pattern to show. Your own counts will differ, because every run is random.

Notice that the counts themselves drift *further* from the expected number as the trials go up (3 away, then 8, then tens). It is the **proportions** that settle down.

### Watch it settle

{{TOOLS}} › **Proportion so far** draws the proportion after each trial, with a dashed line at the true probability. {{LEFT}} {{RIGHT}} choose the outcome to follow. {{TOOLS}} › **Counts** goes back to the bars.

@row
@shot prob-share | Proportion of sevens over 360 rolls of two dice: it swings widely at first, then stays near the dashed line at 0.167 | Sevens in 360 rolls: wild at first.
@shot prob-share-long | Proportion of sevens over 9000 rolls: after a few thousand the line lies almost on the dashed line | 9000 rolls: it settles on 1/6.
@endrow

Nothing pulls the proportion back after a run of luck. The early rolls simply count for less and less.

## Biased objects

**Bias** gives each face (or side, or sector) a weight from 0 to 999; the probability of a face is its weight divided by the total. **Initialize** sets every weight back to 1.

### Example: a loaded die

Give face 6 a weight of 3 and the others 1: then $P(6) = \frac38 = 0.375$ and each other face has $\frac18$.

@row
@shot prob-bias | Bias: Faces 1 to 5 weight 1, probability 0.1250 each; Face 6 weight 3, probability 0.3750; Initialize | Weights and the probabilities they give.
@shot prob-loaded | Setup: Die, 1 object, Bias Biased, 360 trials | One loaded die.
@endrow

@shot prob-loaded-results | Results for 360 rolls of the loaded die: about 45 each for faces 1 to 5 and about 140 for face 6, with white expected lines at 45 and 135; mean 4.186111111 | 360 rolls of the loaded die. The expected lines follow the weights.

Could you tell from data that a die is loaded? Count the outcomes and run a χ² [goodness-of-fit test](statistics-tests.md#is-the-die-fair-goodness-of-fit) against equal probabilities in Statistics: with this many sixes the p-value is tiny.

### Example: an unfair spinner

A prize wheel has 5 sectors with weights 4, 3, 1, 1 and 1. The weights add up to 10, so $P(1) = \frac{4}{10}$ and $P(5) = \frac{1}{10}$.

@row
@shot prob-spinner-run | Run tab: a spinner with 5 sectors, trial 1 of 500, last 5 | One spin.
@shot prob-spinner | 500 spins: about 205, 140, 45, 45 and 65, with expected lines at 200, 150, 50, 50 and 50 | 500 spins, and the expected 200, 150, 50, 50, 50.
@endrow

The weights set the chances; the wheel is still drawn with equal sectors.

## Dice with other sides

**Sides** makes the die a tetrahedron (4), a cube (6), an octahedron (8), a 10-sided die, a dodecahedron (12) or an icosahedron (20).

@row
@shot prob-d20-run | Run tab: two 20-sided dice drawn as hexagons showing their numbers | Two 20-sided dice.
@shot prob-d20 | 2000 rolls of two 20-sided dice: totals from 2 to 40, rising to a peak at 21 and falling again | 2000 rolls: the same triangle as with two cubes.
@endrow

Is one 12-sided die the same as two 6-sided dice? Try both. One 12-sided die gives every number from 1 to 12 equally often; two cubes never give 1, and give 7 far more often than 12.

## Three coins

Toss three coins 400 times. Are 0, 1, 2 and 3 heads equally likely?

@row
@shot prob-coins3-run | Run tab: three coins showing H, T and H; last: 2 heads | One trial: three coins.
@shot prob-coins3 | 400 trials: about 50, 150, 150 and 50 for 0, 1, 2 and 3 heads; mean 1.4725 heads | 400 trials.
@endrow

No. There is one way to get three heads (HHH) but three ways to get two (HHT, HTH, THH), so the expected counts are 50, 150, 150 and 50. This is the binomial distribution with n = 3 and p = 0.5: compare it with [Distributions](distributions.md).

## Cards: with and without replacement

With **replacement**, each card goes back before the next draw, so every draw is the same. Without it, the deck runs down: draw all 52 and every rank has come up exactly 4 times.

@row
@shot prob-cards-run | Run tab: trial 1 of 52, 8 of Spades, 51 cards left | Without replacement: 51 cards left.
@shot prob-cards | 52 draws without replacement: exactly 4 of every rank and 13 of every suit | The whole deck: no luck involved.
@endrow

**Deck** changes to 32 cards, from 7 to ace, as in many European games. Without replacement, **Packs** shuffles up to 8 packs together, as casinos do for blackjack: the more packs, the less each card changes the chances of the next.

@row
@shot prob-deck-setup | Setup: Card Draw, Deck 32 cards (7 to ace), Replacement Off, Packs 2, Trials 64 | Two packs of 32.
@shot prob-deck-results | 64 draws: exactly 8 of each rank from 7 to ace | All 64 cards drawn: 8 of each rank.
@endrow

The bottom line of Results counts the suits and the colours too. For the chances of a hand, use the [hypergeometric distribution](distributions.md#hypergeometric-a-hand-of-cards).

## Marbles from a bag

A bag holds 5 red, 3 blue and 2 green marbles, and you draw 2. How often are both red?

1. Choose **Marbles**. Select **In the bag** and press {{OK}} to set the number of each colour (up to 20).
2. Set **Draw at a time** to 2 (up to 5) and **Put back** to No.
3. Set **Count** to Red.

@row
@shot prob-marbles-setup | Setup: Marbles, in the bag 5 red, 3 blue, 2 green, draw at a time 2, put back No, count Red, 900 trials | The bag and the draw.
@shot prob-marbles-run | Run tab: two drawn marbles above the bag, with the eight that are left inside | One trial. The letters name the colours.
@endrow

@shot prob-marbles | Results of 900 trials: bars for 0, 1 and 2 red, with 2 picked and an expected share of 22.2% | How often 0, 1 and 2 of them are red.

In theory, $P(\text{both red}) = \frac{5}{10} \times \frac{4}{9} = \frac{2}{9} = 22.2\%$: after one red, only 4 of the 9 marbles left are red. Set **Put back** to Yes and it becomes $\frac{5}{10} \times \frac{5}{10} = 25\%$.

Every trial starts with a full bag. With **Draw at a time** 1, the bars are the colours themselves.

## Every trial, and saving to lists

The **Trials** tab lists what each trial gave. {{UP}} {{DOWN}} and the page keys scroll.

@row
@shot prob-trials | Trials tab: trials 351 to 360 with die 1, die 2 and the total | The last of 360 rolls.
@shot prob-save | Save to lists: Totals to List 1, Each die and the total to List 1, 2, 3, Outcomes and counts to List 1, 2 | {{TOOLS}} › **Save to lists**.
@endrow

{{TOOLS}} › **Save to lists** copies the trials to empty lists, and the menu says which ones, so nothing you have is overwritten. The lists are then ready for:

- [Statistics](statistics.md), for the mean and standard deviation, a [histogram](statistics-plots.md) or a [χ² test](statistics-tests.md#is-the-die-fair-goodness-of-fit) on **Outcomes and counts**.
- the [Calculator](calculator.md#lists), for its list functions.
- the [Spreadsheet](spreadsheet.md), and from there a [Python](python.md) program.

Colours are stored as 1 red, 2 blue, 3 green, 4 yellow and 5 white, and cards by rank, from 1 for an ace to 13 for a king.

## Random numbers

**Random Numbers** picks whole numbers in a range, all equally likely: a raffle (1 to 99), or a day of the month (1 to 31). Set a **seed** to get the same numbers again, so that a whole class can work with the same data.

@shot prob-random | 1000 random numbers from 1 to 20: the counts run from about 36 to 61, with 50 expected | 1000 numbers from 1 to 20.

## The TOOLS menu

On the Run and Results tabs, {{TOOLS}} has **Run all trials**, **Reset counts**, **Proportion so far**, **Save to lists…** and **Result graph…**, where **Maximum Scale** fixes the height of the graph (Auto, or a value you set) and **Trials per OK** sets how many trials each {{OK}} runs.

@row
@shot prob-tools | The Probability menu: Run all trials, Reset counts, Result graph…, Proportion so far, Save to lists… | {{TOOLS}} on Run or Results.
@shot prob-graph-menu | Result graph: Maximum Scale Auto, Trials per OK 10 | Result graph settings.
@endrow

## Related pages

- [A probability tree and conditional probability](../examples/probability-tree.md)
- [The birthday problem in Python](../examples/birthday-problem.md): write your own simulation.
