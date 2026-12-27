#!/usr/bin/env python3.13
"""Exact Set Cover benchmark entry.

Reads one test batch from MAKEFUN_INPUT_DIR (fallback /input), the single
<id>.in file, and writes the minimum subset count per instance (or -1) to
<id>.out in MAKEFUN_OUTPUT_DIR (fallback /output).

Method: bitmask branch and bound.
- bitmask per subset over U <= 40 elements (Python int)
- drop empty and dominated subsets (A subseteq B => drop A)
- greedy cover = initial upper bound
- DFS with MRV branching, packing lower bound, memo on uncovered mask
Deterministic: no randomness, no wall clock, fixed ordering.
"""
import os
import sys

sys.setrecursionlimit(1000000)


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_text(path, text):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)


def solve_instance(U, full, masks, popc):
    # union -> impossible check
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1

    items = [(m, c) for m, c in zip(masks, popc) if m != 0]
    if not items:
        return -1
    items.sort(key=lambda x: -x[1])

    # dominance removal: process larger first; drop A subseteq an earlier (larger/equal) kept B
    keep = []
    kmasks = []
    for m, c in items:
        dom = False
        for km in kmasks:
            if (m & ~km) == 0:
                dom = True
                break
        if not dom:
            keep.append((m, c))
            kmasks.append(m)
    items = keep

    for m, c in items:
        if m == full:
            return 1

    masks2 = tuple(m for m, _ in items)
    popc2 = tuple(c for _, c in items)

    elem_subs = [[] for _ in range(U)]
    for i, m in enumerate(masks2):
        mm = m
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            mm ^= b
            elem_subs[e].append(i)
    for e in range(U):
        elem_subs[e].sort(key=lambda i: -popc2[i])

    conflict = [0] * U
    for m in masks2:
        t = m
        elems = []
        while t:
            b = t & -t
            e = b.bit_length() - 1
            t ^= b
            elems.append(e)
        for e in elems:
            conflict[e] |= m

    maxsz = max(popc2)

    # greedy upper bound
    uncovered = full
    ub = 0
    while uncovered:
        best_i = -1
        best_cov = 0
        for i, m in enumerate(masks2):
            cov = (m & uncovered).bit_count()
            if cov > best_cov:
                best_cov = cov
                best_i = i
        if best_cov == 0:
            break
        uncovered &= ~masks2[best_i]
        ub += 1

    best = [ub]
    memo = {}

    def lb_pack(uc):
        cnt = 0
        while uc:
            b = uc & -uc
            e = b.bit_length() - 1
            uc ^= b
            cnt += 1
            uc &= ~conflict[e]
        return cnt

    # locals bound in the hot loop for speed
    _masks = masks2
    _popc = popc2
    _elem_subs = elem_subs
    _best = best
    _memo = memo

    def dfs(uc, used):
        if uc == 0:
            if used < _best[0]:
                _best[0] = used
            return
        if used >= _best[0] - 1:
            return
        prev = _memo.get(uc)
        if prev is not None and used >= prev:
            return
        _memo[uc] = used
        need = lb_pack(uc)
        cnt = uc.bit_count()
        need2 = (cnt + maxsz - 1) // maxsz
        if need2 > need:
            need = need2
        if used + need >= _best[0]:
            return
        best_cand = None
        t = uc
        while t:
            b = t & -t
            e = b.bit_length() - 1
            t ^= b
            cand = [i for i in _elem_subs[e] if _masks[i] & uc]
            if best_cand is None or len(cand) < len(best_cand):
                best_cand = cand
                if len(cand) <= 1:
                    break
        for i in best_cand:
            dfs(uc & ~_masks[i], used + 1)

    dfs(full, 0)
    return best[0]


def solve_batch(data):
    lines = data.split("\n")
    n = len(lines)
    pos = 0

    def nxt():
        nonlocal pos
        while pos < n and lines[pos] == "":
            pos += 1
        if pos >= n:
            return None
        line = lines[pos]
        pos += 1
        return line

    first = nxt()
    if first is None:
        return []
    T = int(first.split()[0])
    out = []
    for _ in range(T):
        header = nxt().split()
        U = int(header[0])
        M = int(header[1])
        full = (1 << U) - 1
        masks = []
        popc = []
        for _ in range(M):
            parts = nxt().split()
            k = int(parts[0])
            m = 0
            for s in parts[1:1 + k]:
                m |= 1 << int(s)
            masks.append(m)
            popc.append(m.bit_count())
        out.append(str(solve_instance(U, full, masks, popc)))
    return out


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    in_name = None
    for name in os.listdir(indir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    data = read_text(os.path.join(indir, in_name))
    answers = solve_batch(data)
    text = "\n".join(answers)
    if text:
        text += "\n"
    write_text(os.path.join(outdir, in_name[:-3] + ".out"), text)


if __name__ == "__main__":
    main()
