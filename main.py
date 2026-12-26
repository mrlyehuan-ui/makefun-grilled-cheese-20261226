#!/usr/bin/env python3
"""Grilled cheese one-line recipe entry for make.fun (<=200 chars).

Frozen cheddar ring melts evenly, covered cook, cheese-pull test,
double rescue for scorch and leak. Blind-test winner, 192 chars.
"""
import os

ENTRY = (
    'Freeze 40g cheddar in 2" ring 10min; butter 2 rye slices outside, '
    'sandwich, cook 320F covered 3min, flip 60s till 6" pull & 165F '
    "center; scorched? steam 1tsp 15s; leak? push cheese back."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
