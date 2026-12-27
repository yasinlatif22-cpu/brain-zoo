"""Worm result across input-weight seeds (IC and net Sharpe percentile against 199 degree-matched rewirings).

Run from the brain-zoo root after `python -m zoo.get_data`:  python seeds.py
"""
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, ".")
from zoo import brains as B, reservoir as R
px=pd.read_csv("data/raw/prices.csv",parse_dates=["date"],index_col="date")[["V","MA","SPY"]]
X,y,_=R.features(px); w=B.adult(); rng=np.random.default_rng(2026)
nets=[(w.pre,w.post,w.w)]+[B.configuration(w,rng) for _ in range(199)]
Ws=[w.matrix(R.RHO,*n) for n in nets]
for seed in range(8):
    Win=R.input_weights(w.n,w.sensory,seed)
    S,_=R.simulate(Ws,[Win]*len(Ws),[w.motor]*len(Ws),X)
    p,m=R.walk_forward(S,y); s=R.score(p,y,m)
    print(f"input seed {seed}: real IC {s['ic'][0]:+.4f} beats {100*(s['ic'][1:]<s['ic'][0]).mean():5.1f}% | real net Sharpe {s['sharpe_net'][0]:+.2f} beats {100*(s['sharpe_net'][1:]<s['sharpe_net'][0]).mean():5.1f}%",flush=True)
