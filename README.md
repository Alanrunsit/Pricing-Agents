# Pricing Agents

Two learning agents set prices against each other, over and over. Do they learn to keep prices high without being told to cooperate?

This is a small replication of Calvano, Calzolari, Denicolò and Pastorello, "Artificial Intelligence, Algorithmic Pricing, and Collusion" (American Economic Review, 2020). It is not a new result.

**Status:** the market is built. The learning agents come next.

## The market

Two firms sell similar products. Each customer buys from one of them or buys nothing, and cheaper products get more customers (logit demand). The settings are the paper's baseline: quality 2, cost 1, outside option 0, mu 0.25.

| | Price | Profit per firm |
|---|---|---|
| Competing (Nash) | 1.473 | 0.223 |
| Acting as one team (monopoly) | 1.925 | 0.337 |

Later steps compare the agents' prices to these two numbers.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python market.py
python -m pytest
```

## Limitations

- Prices are searched on a grid with steps of 0.001, so the benchmarks are accurate to about three decimals.
- Only the paper's baseline market is covered: two identical firms.

## What I learned

### Python

- The loop needed `x = best_reply(x)` because each round is determined by the previous result of `x`.
- Another thing was `np.argmax`.

### Concepts

- A small `mu` makes customers sensitive to price.
- Nobody moves from 1.473 because the best reply to 1.473 is also 1.473, which means changing the price won't improve your profit.
- Keeping a high price is hard even though both firms like it. Undercutting even slightly increases your own profit while lowering your rival's. Against a rival at 1.925, cutting to 1.662 raises your profit from 0.337 to 0.412, while your rival's drops from 0.337 to 0.201. This causes a cycle of undercutting your competitor to maximize your profits while your competitor faces the consequence. The cycle doesn't go on forever: it stops at 1.473, where undercutting no longer pays.

## Who wrote what

- `market.py`: Alan, with VS Code autocomplete
- `tests/`: AI-written
- This README: drafted by AI, except "What I learned", which is Alan's own words with light edits
- An AI tutor (Claude) gave explanations, hints and code review
