# Brain Zoo

**Is a human brain the best shape for investing?** Brain Zoo wires trading models with the real nervous systems of animals,
gives each the same market, and tests whether its actual wiring beats fake brains of the same size. Three species so far: a
worm, a fruit fly larva and a human. Open project.

![A worm's 300 neurons at their real positions, lighting up as it trades Visa against Mastercard during the March 2020 crash](images/brain.gif)

## The answer so far

| brain | size | real wiring beats ... of its rewired fakes | net Sharpe |
|---|---|---|---|
| worm (*C. elegans*) | 300 neurons | **0.5%** | 0.35 |
| fruit fly larva | 2,952 neurons | **80%** | -0.04 |
| human | 414 brain regions | **92%** | 0.24 |

- **Wiring alone is not an edge.** Any brain, real or fake, beats a plain regression on the same inputs (worm: net Sharpe
  0.35 against -0.30), mostly by trading less often. But the worm's own wiring
  predicts worse than 99.6% of rewired copies of itself.
- **More complex animals rank higher** against their fakes, but none clears the 95% bar for evidence, and the human map is
  brain regions measured by MRI, not neurons.
- **The older the worm, the worse its wiring trades.** A newborn larva's brain ranks mid-pack against its rewirings; an
  adult's ranks at the bottom. Noticed after the run, so a hypothesis to test, not a finding.
- **The profit sits in 2018-2022** (worm net Sharpe 0.80) and is about zero
  before and after. This is a research question, not a strategy to trade.

## How a brain trades

![Six market features go into the sensory neurons, echo through the real wiring, and a ridge regression reads a long/short trade off the motor neurons; the same test runs on rewired, random and role-shuffled fake brains](images/how_it_works.png)

The real brain is the recurrent layer of an echo-state network: it is never trained, only read out. Every brain, real or
fake, gets the same inputs, readout, dates and costs, and every setting was fixed before the first run.

## Worm vs fly vs human

![Worm, fruit fly larva and human brains ranked against their own fake brains](images/species.png)

Raw scores are not comparable across brains of different sizes, so each brain is only ranked against fakes of itself. Two
rules a person would write, scored the same way, are on the right: betting that the Visa-Mastercard gap reverts carries
about as much information as the human brain model (IC 0.035) but loses money after costs
(-0.09).

## Specimen 01: the worm, in depth

![The real worm against 1,200 fake brains](images/vs_nulls.png)

![The worm's brain at eight ages, ranked against its rewirings](images/growing_up.png)

Full method, tables by period and every caveat: [`docs/WRITEUP.md`](docs/WRITEUP.md).

## Next specimens

| specimen | why | data |
|---|---|---|
| adult fruit fly | about 140,000 neurons; circuits for motion, navigation, memory | FlyWire, Dorkenwald et al. 2024, *Nature* |
| sea squirt larva | 177 neurons; a chordate, our distant relative | Ryan et al. 2016, *eLife* |
| mouse visual cortex | a cubic millimetre of mammal cortex | MICrONS consortium 2025, *Nature* |
| human cortex, neuron level | a cubic millimetre of human temporal cortex, about 57,000 cells | Shapson-Coe et al. 2024, *Science* |
| ant colony, bee swarm, slime mould, octopus | decisions with no central brain, written as trading rules | behavioural models |

**What would count as an answer:** a real brain that beats its own fakes on a pre-registered test, on data it has never
seen, after costs, in more than one market.

## Reproduce

Tested with Python 3.13 and the versions in `requirements.txt`.
```bash
pip install -r requirements.txt
python -m pytest                 # 6 tests: null brains keep what they claim to keep; no prediction sees its target
python -m zoo.get_data           # connectomes (pinned commits) and Yahoo prices into data/raw/ (git-ignored)
python -m zoo.run                # about 10 minutes on a laptop; writes results/summary.json
python -m zoo.figures            # every image in images/
```

| file | what it does |
|---|---|
| `zoo/brains.py` | loads the worm, fly larva and human wiring; builds the rewired, random and role-shuffled fakes |
| `zoo/reservoir.py` | market features, the brain simulation, the walk-forward readout and scoring |
| `zoo/run.py` | runs every brain and fake; writes `results/summary.json` |
| `zoo/figures.py` | the plates, the GIF and the social preview |
| `tests/test_zoo.py` | checks the fakes and the no-lookahead guarantee |

## Data and sources

- Worm: Cook et al. (2019), *Nature* 571:63-71 (whole animal); Witvliet et al. (2021), *Nature* 596:257-261 (eight ages);
  OpenWorm `c302` and `CElegansNeuroML` (neuron roles, soma positions).
- Fruit fly larva: Winding et al. (2023), *Science* 379:eadd9330, via `brain-networks/larval-drosophila-connectome`.
- Human: Human Connectome Project structural connectivity (207 adults) as distributed with the ENIGMA Toolbox (Larivière et
  al. 2021, *Nature Methods*), Schaefer et al. (2018) parcellation.
- Prices: Yahoo Finance daily adjusted closes for V, MA and SPY. Downloaded on your machine and never committed; no image
  shows a price.
