"""Exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz" bounty.

Reads the single batch file from /input/<id>.in and writes one answer per
case to /output/<id>.out.  Pure standard library, no network.

Per case the solver picks the cheapest exact method for the bound the case
meets: all-items-fit sum, DP over capacities (explicit reverse loop for
small W, list-comprehension slice update for large W), DP over values, or
meet-in-the-middle for n <= 30.  Method choice is by rough operation count
(n*W vs n*total-value vs 2**(n/2)).
"""

import os
from bisect import bisect_right


def cap_dp_loop(items, W):
    """DP over capacities, explicit reverse loop (fastest for small W)."""
    dp = [0] * (W + 1)
    for wt, val in items:
        for w in range(W, wt - 1, -1):
            nv = dp[w - wt] + val
            if nv > dp[w]:
                dp[w] = nv
    return dp[W]


def cap_dp_comp(items, W):
    """DP over capacities via list-comprehension slice update.

    For each item, new dp[w] = max(old dp[w], old dp[w-wt] + val); the slice
    dp[wt:] is a copy of the old values, so the comprehension reads only
    pre-item values.  Faster than the explicit loop for large W.
    """
    dp = [0] * (W + 1)
    for wt, val in items:
        dp[wt:] = [x if x >= y + val else y + val
                   for x, y in zip(dp[wt:], dp)]
    return dp[W]


def cap_dp(items, W):
    if W <= 128:
        return cap_dp_loop(items, W)
    return cap_dp_comp(items, W)


def val_dp(items, total_value, W):
    """DP over values: dp[v] = min weight achieving value v (INF if none).

    Answer is the largest v whose minimum weight fits in W.
    """
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for wt, val in items:
        for v in range(total_value, val - 1, -1):
            nw = dp[v - val] + wt
            if nw < dp[v]:
                dp[v] = nw
    for v in range(total_value, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _subsets(items):
    """All (weight, value) subset sums of a small item list."""
    out = [(0, 0)]
    for wt, val in items:
        out += [(w + wt, v + val) for w, v in out]
    return out


def mitm(items, W):
    """Meet in the middle for n <= 30."""
    n = len(items)
    half = n // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    # Prune right half: sort by weight, keep only Pareto-optimal pairs
    # (increasing weight, strictly increasing value).
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if w > W:
            continue
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_case(items, W):
    """items: list of (weight, value) with 1 <= weight <= W, value > 0."""
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for wt, val in items:
        total_w += wt
        total_v += val
    if total_w <= W:
        return total_v
    # Cost estimates (rough operation counts) for each exact method.
    cap_cost = n * W if W <= 2000000 else 1 << 62
    val_cost = n * total_v if total_v <= 2000000 else 1 << 62
    mitm_cost = (1 << (n // 2 + 1)) if n <= 34 else 1 << 62
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        return cap_dp(items, W)
    if val_cost <= mitm_cost:
        return val_dp(items, total_v, W)
    return mitm(items, W)


def main():
    names = sorted(n for n in os.listdir('/input') if n.endswith('.in'))
    name = names[0]
    case_id = name[:-3]
    with open(os.path.join('/input', name), 'rb') as f:
        data = f.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out_lines = []
    for _ in range(t):
        n_in = next(it)
        W = next(it)
        items = []
        for _ in range(n_in):
            wt = next(it)
            val = next(it)
            if wt <= W and val > 0:
                items.append((wt, val))
        out_lines.append(str(solve_case(items, W)))
    os.makedirs('/output', exist_ok=True)
    with open(os.path.join('/output', case_id + '.out'), 'w') as f:
        f.write('\n'.join(out_lines) + '\n')


if __name__ == '__main__':
    main()
