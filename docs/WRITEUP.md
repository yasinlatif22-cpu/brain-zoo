# Brain Zoo: full write-up

**Status: open project. Three species tested: a worm, a fruit fly larva and a human.**

> **Correction, December 2026.** Every percentile in the tables below uses a single input-weight seed. For the worm,
> re-running with 8 seeds against 199 rewirings moves its IC rank from 0.5% to 97% (median 35%) and its net Sharpe rank
> from 8% to 97% (median 51%) ([`seeds.py`](../seeds.py), prices through 22 December 2026). The claims that the worm's
> wiring is worse than its rewirings, that older worms trade worse, and that the ranking follows complexity are withdrawn
> until tested across seeds. The tables are kept as the seed-0 record.

Almost every trading strategy is designed by a human brain. Humans are good at stories, analogies and long-range
planning, and are known to be bad at some things markets punish: loss aversion, overconfidence, seeing patterns in noise.
Other nervous systems solve different problems with different wiring. A worm finds food with 300 neurons. A fruit fly steers
through wind with about 140,000. Ant colonies and bee swarms make group decisions with no brain in charge.

So the question this project keeps open is: **does the shape of a brain matter for reading markets, and is ours the best
shape?** The test is the same for every organism: put its real wiring diagram (or a model of how it decides) in front of the
same market data, read a trade out of it, and compare it with fake brains of the same size. If wiring matters, real brains
should beat their fakes. If they don't, the lesson is about markets and models rather than about animals.

## Specimen 01: *C. elegans* (done)

![A worm's nervous system, 300 neurons at their real positions, lighting up as it trades Visa against Mastercard in early 2020](../images/brain.gif)

**Setup.** The adult hermaphrodite connectome (Cook et al. 2019; 300 neurons, 5,044 connections, synapse counts as weights,
GABAergic neurons inhibitory) is used as the recurrent weights of an echo-state reservoir. Each day its 111 sensory neurons
receive six standardized features of the V/MA spread (1-, 5- and 20-day spread return, 60-day z-score, S&P 500 return,
20-day spread volatility). A ridge regression on its 147 motor neurons predicts the spread's move from the next close to the
close after, refitted every 63 sessions on the prior 756 (walk-forward). The trade is long V / short MA or the reverse, by
the sign of the prediction. All settings were fixed before the first run and not tuned (`zoo/reservoir.py`). Out-of-sample
test: 17 March 2014 to 8 December 2026, 3,203 sessions. Prices are Yahoo Finance adjusted closes and are not committed.

**Fake brains.** 500 rewirings that keep every neuron's number of inputs and outputs; 500 random graphs with the same
neurons, connection count and weights; 200 copies of the real wiring with sensory and motor labels shuffled; and a "no brain"
ridge regression on the six features directly.

![The real worm against 1,200 null brains](../images/vs_nulls.png)

| | IC | net Sharpe (2 bp per leg) | real worm beats |
|---|---|---|---|
| real worm | 0.052 (t 2.9) | 0.35 | |
| rewired, same degrees (median of 500) | 0.061 | 0.32 | 0.4% on IC, 58% on Sharpe |
| random wiring (median of 500) | 0.056 | 0.31 | 18% on IC, 65% on Sharpe |
| real wiring, roles shuffled (median of 200) | 0.055 | 0.21 | 25% on IC, 82% on Sharpe |
| no brain | 0.043 | -0.30 | |

**What it shows.**
1. **The worm's rank depends on the seed.** On seed 0 every reservoir, real or fake, has an IC near 0.05-0.06 and a better
   net Sharpe than the plain regression, mostly because its predictions flip sign less often (on 24% of days against
   37%). The real worm beat the plain regression on net Sharpe on all 8 seeds. Where it sits among its fakes changes
   with the seed (see the correction above).
2. **The edge, such as it is, lives in one period.** On seed 0, real-worm net Sharpe is -0.01 in 2014-2017, 0.80 in 2018-2022 and 0.02
   in 2023-2026. A strategy that works only in the years containing March 2020 is not established.
3. **Age (seed 0 only, not re-tested).** The brain (nerve ring) connectomes of Witvliet et al. (2021) at eight
   ages, each against 100 rewirings of itself:

![The real brain's rank against its rewirings at eight ages](../images/growing_up.png)

| age | L1 0h | L1 5h | L1 8h | L1 16h | L2 23h | L3 27h | adult 50h | adult 50h |
|---|---|---|---|---|---|---|---|---|
| neurons | 161 | 162 | 162 | 168 | 174 | 175 | 180 | 180 |
| real brain beats ... of its rewirings (IC) | 42% | 58% | 52% | 11% | 6% | 1% | 1% | 0% |

No age trend is claimed from this table: it rests on one seed, and the whole-animal worm's rank moves widely across seeds.

**Limits.** One pair, one feature set, one set of reservoir settings; a 2 bp-per-leg cost with no market impact; the sign
convention for synapses (only GABA inhibitory) is a simplification; gap junctions are treated as positive directed links in
the null brains; percentiles are against 100-500 nulls, so the smallest are coarse; one input-weight seed except where stated.

## Specimens 02 and 03: fruit fly larva and human

Same market, same six inputs, same readout model, dates and costs. Each brain is tested only against fake versions of
itself (200 rewirings that keep every node's number of connections, and 200 random graphs), because raw scores are not
comparable across brains of different sizes. The question for each species is the same: does its real wiring beat its
fakes?

- **Fruit fly larva** (Winding et al. 2023): the first complete insect brain, 2,952 neurons and 110,140 connections.
  The market enters through its 430 sensory neurons and the trade is read from its 346 descending neurons, the brain's
  commands to the body. The data carry no transmitter signs, so every connection is excitatory.
- **Human** (Human Connectome Project, group average of 207 adults, via the ENIGMA Toolbox): no human brain has been mapped
  neuron by neuron, so this is the wiring between 414 brain regions measured by diffusion MRI (400 cortical regions in the
  Schaefer parcellation plus 14 subcortical), each region holding millions of neurons. The market enters through visual
  cortex (61 regions: reading the screen) and the trade is read from somatomotor cortex (77 regions: the hand that places
  it). Links are undirected and unsigned.

![Worm, fruit fly larva and human brains ranked against their own fake brains](../images/species.png)

| | nodes | IC | net Sharpe | real brain beats ... of its rewirings | ... of its random graphs |
|---|---|---|---|---|---|
| worm | 300 neurons | 0.052 | 0.35 | 0.5% | 12% |
| fruit fly larva | 2,952 neurons | 0.022 | -0.04 | 80% | 62% |
| human | 414 regions | 0.034 | 0.24 | 92% | 86% |

**What it shows.** On seed 0 the ranking followed complexity. The worm's position does not survive other seeds, and the
fly and human have not been re-run, so no ordering is claimed. The human brain is also measured at a completely
different scale (regions, not neurons) with different input and output choices.

**A human mind, no brain model.** Two rules a person would write, scored the same way: bet that the spread reverts (minus
its 60-day z-score) has IC 0.035 and net Sharpe -0.09; bet that it trends
(its 20-day move) has IC -0.039 and net Sharpe -0.44. The simple reversion
idea carries about as much information as the human connectome reservoir did on seed 0, where the reservoir turned it into
a better trade after costs (0.24 against -0.09).

## Next specimens (open)

| specimen | why it is interesting | data |
|---|---|---|
| adult fruit fly | about 140,000 neurons; dedicated circuits for motion, navigation, memory | FlyWire, Dorkenwald et al. 2024, *Nature* |
| sea squirt larva | 177 neurons; a chordate, our distant relative | Ryan et al. 2016, *eLife* |
| mouse visual cortex | a cubic millimetre of mammal cortex, closest to a human sample | MICrONS consortium 2025, *Nature* |
| human cortex, neuron level | a cubic millimetre of human temporal cortex, about 57,000 cells | Shapson-Coe et al. 2024, *Science* |

Not every way of thinking is a wiring diagram. These are models of how a group or an unusual body decides, and would be
tested the same way:

| organism | how it decides | as a trader |
|---|---|---|
| ant colony | pheromone trails that strengthen with use and evaporate | trend following with built-in forgetting |
| honeybee swarm | scouts recruit for options until one reaches a quorum | many weak signals vote; trade only at agreement |
| slime mould (*Physarum*) | tubes that carry flow thicken, idle tubes die | reinforce what paid, prune what did not |
| octopus | most neurons in the arms, which act semi-independently | an ensemble of small local models |
| human | stories, loss aversion, overconfidence | the reversion and trend rules above, written by a person |

**What would count as an answer.** A real brain (or decision model) that beats its own null brains on a pre-registered test,
on data it has never seen, after costs, on more than one market. Until then the honest answer to "is our brain the best for
investing?" is: we don't know. The worm's result changes with the random seed, and the fly and human have only been run
on one.

## Reproduce
```bash
pip install -r requirements.txt
python -m zoo.get_data           # connectomes (pinned commits) and prices from Yahoo, into data/raw/
python -m zoo.run                # about 10 minutes; writes results/summary.json and results/run.npz
python -m zoo.figures            # images/*.png and images/brain.gif
python seeds.py                  # worm result across 8 input seeds
python -m pytest
```

**Sources.** Cook et al. (2019), *Nature* 571:63-71 (whole-animal connectome); Witvliet et al. (2021), *Nature* 596:257-261
(eight developmental stages); OpenWorm `c302` and `CElegansNeuroML` (data files, neuron roles and soma positions); Winding et
al. (2023), *Science* 379:eadd9330 (fruit fly larva connectome, mirrored by `brain-networks/larval-drosophila-connectome`);
Human Connectome Project (Van Essen et al. 2013) structural connectivity as distributed with the ENIGMA Toolbox (Larivière
et al. 2021, *Nature Methods*), Schaefer et al. (2018) parcellation; Yahoo Finance (prices).
