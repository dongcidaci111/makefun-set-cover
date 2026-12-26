"""Exact minimum set cover for a batch of instances, least CPU wins.

Each instance gives a universe of U elements (U <= 40) and M subsets
(M <= 64); the answer is the fewest subsets covering every element, or
-1 when some element is in no subset. Subsets are Python int bitmasks.

Method, per instance:
- drop duplicate/empty subsets and any subset contained in another;
- lower bound: a greedy packing of elements no two of which share a
  subset (each such element needs its own subset), and U / largest
  subset size rounded up;
- upper bound: greedy cover with redundant subsets removed, tightened
  by a width-10 beam search over the same branching when the gap is
  at least two;
- exact proof by iterative deepening: depth-first decision search
  "cover with at most K subsets" for K from the lower bound up,
  branching on the uncovered element contained in the fewest subsets,
  pruned by the packing bound and a memo of failed uncovered masks.

Reads the single file in MAKEFUN_INPUT_DIR (default /input) and writes
one answer per line to the matching .out file in MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os


def solve(U, masks):
    full = (1 << U) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    ms = sorted({m for m in masks if m}, key=lambda m: -m.bit_count())
    kept = []
    for m in ms:
        for k in kept:
            if m | k == k:
                break
        else:
            kept.append(m)
    ms = kept
    maxsize = ms[0].bit_count()
    cover = [[] for _ in range(U)]
    for m in ms:
        mm = m
        while mm:
            l = mm & -mm
            cover[l.bit_length() - 1].append(m)
            mm ^= l
    co = []
    for e in range(U):
        c = 0
        for m in cover[e]:
            c |= m
        co.append(c)
    order = sorted(range(U), key=lambda e: len(cover[e]))

    def packing(unc):
        cnt = 0
        m = unc
        while m:
            l = m & -m
            cnt += 1
            m &= ~co[l.bit_length() - 1]
        return cnt

    lb = packing(full)
    b = -(-U // maxsize)
    if b > lb:
        lb = b

    # Greedy upper bound, then drop redundant chosen subsets.
    unc = full
    chosen = []
    while unc:
        best = 0
        bestc = -1
        for m in ms:
            c = (m & unc).bit_count()
            if c > bestc:
                bestc = c
                best = m
        chosen.append(best)
        unc &= ~best
    i = 0
    while i < len(chosen):
        rest = 0
        for j, m in enumerate(chosen):
            if j != i:
                rest |= m
        if rest == full:
            chosen.pop(i)
        else:
            i += 1
    ub = len(chosen)
    if lb >= ub:
        return ub

    # Beam search for a tighter upper bound when the gap allows it:
    # states are uncovered masks, kept by packing bound then size, and
    # any state that cannot beat the current upper bound is dropped.
    if ub - lb >= 2:
        states = {full}
        depth = 0
        while depth < ub - 1:
            nxt = {}
            for u in states:
                for e in order:
                    if u >> e & 1:
                        break
                for m in cover[e]:
                    r = u & ~m
                    if r not in nxt:
                        nxt[r] = packing(r) if r else 0
            depth += 1
            if 0 in nxt:
                ub = depth
                break
            items = [(u, v) for u, v in nxt.items() if depth + v < ub]
            if not items:
                break
            items.sort(key=lambda kv: (kv[1], kv[0].bit_count()))
            states = {u for u, _ in items[:10]}
        if lb >= ub:
            return ub

    cover_t = [tuple(c) for c in cover]
    for K in range(lb, ub):
        memo = {}

        def dfs(unc, k, cover=cover_t, order=order, co=co, memo=memo,
                maxsize=maxsize):
            if not unc:
                return True
            if k == 0:
                return False
            if unc.bit_count() > k * maxsize:
                return False
            cnt = 0
            m = unc
            while m:
                l = m & -m
                cnt += 1
                if cnt > k:
                    return False
                m &= ~co[l.bit_length() - 1]
            seen = memo.get(unc)
            if seen is not None and seen >= k:
                return False
            for e in order:
                if unc >> e & 1:
                    break
            for s in cover[e]:
                if dfs(unc & ~s, k - 1):
                    return True
            seen = memo.get(unc)
            if seen is None or k > seen:
                memo[unc] = k
            return False

        if dfs(full, K):
            return K
    return ub


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(inp + "/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    answers = []
    i = 1
    for _ in range(nums[0]):
        U, M = nums[i], nums[i + 1]
        i += 2
        masks = []
        for _ in range(M):
            k = nums[i]
            i += 1
            m = 0
            for e in nums[i:i + k]:
                m |= 1 << e
            i += k
            masks.append(m)
        answers.append(str(solve(U, masks)))
    os.makedirs(out, exist_ok=True)
    with open(out + "/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write("\n".join(answers) + "\n")


main()
