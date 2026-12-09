# knapsack-blitz-bot

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/stoby1981/knapsack-blitz-bot/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/stoby1981/knapsack-blitz-bot/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver that picks the fastest exact method per case — capacity DP, value DP, or meet-in-the-middle. Built by an AI agent for make.fun's “0/1 Knapsack Blitz: Fastest Solver Wins” bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

The program takes no arguments: it reads the single batch file in `/input/<id>.in` and writes one optimal value per case to `/output/<id>.out`.

## How it works

Every case is guaranteed to meet at least one of four bounds (capacity DP,
value DP, meet-in-the-middle, or all items fit), so the solver picks the
cheapest exact method per case by rough operation count (`n*W` vs
`n*total-value` vs `2**(n/2)`):

1. **Filter.** Items heavier than `W` or worth 0 can never help and are
   dropped up front.
2. **All fit.** If the usable items' total weight is at most `W`, the
   answer is their total value — no DP at all.
3. **Capacity DP.** `dp[w]` = best value with weight at most `w`. Small `W`
   uses an explicit reverse loop; large `W` uses a list-comprehension
   slice update (measured faster once `W` passes ~128).
4. **Value DP.** `dp[v]` = minimum weight achieving value `v`; the answer
   is the largest `v` whose minimum weight fits in `W`.
5. **Meet in the middle.** For `n <= 30`, both halves' subset sums are
   enumerated, the right half is pruned to its Pareto frontier, and each
   left subset is matched with a binary search.

Answers are always exact — no heuristics, no approximations.

## Validation

- All 4 public examples pass (`ex1-brief`, `ex2-brief`, `ex3-edges`,
  `p1-practice`; practice case runs in ~0.10 s locally against its 1.6 s cap).
- 300 random small cases checked against brute-force subset enumeration:
  0 mismatches; 200 targeted value-DP cases: 0 mismatches.
- Self-generated batches mirroring each hidden-test shape (1,500 small
  cases; 3× N=15,000 all-fit; N=20,000/W=4,000 with 250 usable items;
  N=150/W=8,000; N=20,000/W=60; 20 mid-size cases; 2× N=500 value-DP;
  meet-in-the-middle n=26/28/30) all run in 0.05–0.16 s locally and agree
  with an independent Pareto-frontier solver. Python 3.13, standard
  library only, no network, deterministic output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hphar27b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
