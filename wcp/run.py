"""Command line:  python -m wcp.run --config configs/toy_arm.json --out outputs/run1"""
import argparse
import json

from .pipeline import run
from .registry import names


def main():
    ap = argparse.ArgumentParser(description="weight change pipeline")
    ap.add_argument("--config", required=False)
    ap.add_argument("--out", default="outputs/run")
    ap.add_argument("--list", action="store_true", help="list registered plug-ins and exit")
    a = ap.parse_args()
    if a.list:
        from . import pipeline  # noqa: F401  (loads plug-ins)

        for kind in ("adapter", "context", "proposer", "edit", "verifier", "rule"):
            print(f"{kind:9s}: {', '.join(names(kind))}")
        return
    run(json.load(open(a.config)), a.out)


if __name__ == "__main__":
    main()
