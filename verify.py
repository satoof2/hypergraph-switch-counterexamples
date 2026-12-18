"""Verify the three certificates, using the extremal-weight lemma in main.pdf."""
from argparse import ArgumentParser
from itertools import combinations
import json
from pathlib import Path


def degrees(edges, n):
    result = [0] * n
    for edge in edges:
        for vertex in edge:
            result[vertex] += 1
    return result


def require(test, message):
    if not test:
        raise ValueError(message)


def verify(record):
    weights, d = record["weights"], record["degrees"]
    n = len(weights)
    require(len(d) == n and len(set(d)) == n, "degrees must be distinct")
    pos, zero = set(), set()
    for e in combinations(range(n), 3):
        value = sum(weights[v] for v in e)
        if value > 0:
            pos.add(e)
        elif value == 0:
            zero.add(e)
    require(len(pos) == record["positive_count"], "wrong positive count")
    require(len(zero) == record["zero_count"], "wrong zero count")
    # Equality with the unconstrained maximum forces all positives and no negatives.
    maximum = sum(sum(weights[v] for v in e) for e in pos)
    require(sum(a*b for a, b in zip(d, weights)) == maximum, "wrong objective")
    a, b = (frozenset(map(tuple, record[key])) for key in ("A", "B"))
    require(a | b <= zero and len(a-b) == len(b-a) == 4, "wrong difference")
    require(len(a) == len(b) == len(record["A"]) == len(record["B"]) == 4,
            "need four distinct triples on each side")
    require(degrees(pos | a, n) == degrees(pos | b, n) == d, "wrong degrees")
    residual = [u-v for u,v in zip(d, degrees(pos, n))]
    # Exhaust every subset, even those of the wrong cardinality.
    solutions = {frozenset(s) for k in range(len(zero)+1)
                 for s in combinations(zero, k) if degrees(s, n) == residual}
    require(solutions == {a,b}, "unexpected completion")
    return {"id":record["id"], "degrees":d, "H":sorted(pos | a), "J":sorted(pos | b)}


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--export", action="store_true",
                     help="write the full edge lists as JSON to stdout")
    args = cli.parse_args()
    data = json.loads(Path(__file__).with_name("certificates.json").read_text())
    require([r["id"] for r in data] == ["eleven", "prism", "tomography"], "wrong cases")
    cases = [verify(r) for r in data]
    if args.export:
        print(json.dumps(cases))
    else:
        for r in cases:
            print(f"{r['id']:10}  n={len(r['degrees'])}  edges={len(r['H']):3}"
                  "  realizations=2  switch size=4")


if __name__ == "__main__":
    main()
