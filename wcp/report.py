"""Tables and plots straight from run logs.

    python -m wcp.report outputs/runA outputs/runB ... --out outputs/report

Writes report.md (a final-check table with mean +- std across runs, and a per-claim
table for each run) and one PNG per final check (bar chart with error bars).
Runs with the same "label" in their config are grouped; error bars are std across runs.
"""
import argparse
import json
import os
from collections import defaultdict

import numpy as np


def load(run_dir):
    recs = [json.loads(line) for line in open(os.path.join(run_dir, "log.jsonl"))]
    cfg_path = os.path.join(run_dir, "config.json")
    cfg = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
    return recs, cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out", default="outputs/report")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    groups = defaultdict(list)  # label -> list of final records
    claim_tables = []
    for r in a.runs:
        recs, cfg = load(r)
        label = cfg.get("label", os.path.basename(r.rstrip("/")))
        final = [x for x in recs if x["step"] == "final"][-1]
        groups[label].append(final)
        rows = [x for x in recs if x["step"] == "claim"]
        claim_tables.append((r, label, rows, final))

    lines = ["# Results", "", ("Mean +- std across runs (each run itself averages its seeds). 'rollout sets used' counts "
             "(policy, seed) evaluations paid for while tuning, a measure of cost."), ""]
    checks = sorted({c for fs in groups.values() for f in fs for c in f["final_checks"]})
    for check in checks:
        metric_names = None
        lines += [f"## {check}", ""]
        rows = []
        for label, fs in groups.items():
            fs = [f for f in fs if check in f["final_checks"]]
            if not fs:
                continue
            start = [f["final_checks"][check]["start"] for f in fs]
            end = [f["final_checks"][check]["end"] for f in fs]
            metric_names = metric_names or list(start[0])
            rows.append((label, len(fs), start, end, [f["weights_changed_fraction"] for f in fs],
                         [len(f["kept"]) for f in fs], [f.get("rollout_sets_used", 0) for f in fs]))
        head = ("| run | n runs | " + " | ".join(f"{m} start | {m} end" for m in metric_names)
                + " | weights changed | edits kept | rollout sets used |")
        lines += [head, "|" + "---|" * (2 + 2 * len(metric_names) + 3)]
        for label, n, start, end, frac, nk, cost in rows:
            cells = []
            for m in metric_names:
                s, e = np.array([x[m] for x in start]), np.array([x[m] for x in end])
                cells += [f"{s.mean():.3f} +- {s.std():.3f}", f"{e.mean():.3f} +- {e.std():.3f}"]
            lines.append(f"| {label} | {n} | " + " | ".join(cells)
                         + f" | {100 * np.mean(frac):.2f}% | {np.mean(nk):.1f} | {np.mean(cost):.0f} |")
        lines.append("")
        _plot(check, rows, metric_names, a.out)
        lines += [f"![{check}]({_png_name(check)})", ""]

    lines += ["# Every claim, per run", ""]
    for r, label, rows, final in claim_tables:
        lines += [f"## {label} ({r})", "", "| id | edit | before | after | gain | 2 SE | kept | why not |", "|---|---|---|---|---|---|---|---|"]
        for x in rows:
            d = x.get("decision", {})
            m = d.get("metric")
            if m is None:
                lines.append(f"| {x['id']} | {x['op']} | | | | | no | {x.get('error', '')} |")
                continue
            lines.append(f"| {x['id']} | {x['op']} | {x['before'][m]:.3f} | {x['after'][m]:.3f} | {d['gain']:+.4f} | "
                         f"{2 * d['se']:.4f} | {'yes' if x['kept'] else 'no'} | {d.get('why_rejected', '')} |")
        lines.append("")
    open(os.path.join(a.out, "report.md"), "w").write("\n".join(lines))
    print("wrote", os.path.join(a.out, "report.md"))


def _png_name(check):
    return "".join(c if c.isalnum() else "_" for c in check) + ".png"


def _plot(check, rows, metric_names, out):
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    m = metric_names[0]
    labels = ["no edit (start)"] + [r[0] for r in rows]
    start_all = np.array([x[m] for r in rows for x in r[2]])
    means = [start_all.mean()] + [np.mean([x[m] for x in r[3]]) for r in rows]
    stds = [start_all.std()] + [np.std([x[m] for x in r[3]]) for r in rows]
    fig, ax = plt.subplots(figsize=(1.6 + 1.3 * len(labels), 3.2))
    ax.bar(range(len(labels)), means, yerr=stds, capsize=4, color="#4C72B0")
    ax.set_xticks(range(len(labels)), labels, rotation=20, ha="right")
    ax.set_ylabel(m)
    ax.set_title(check, fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(out, _png_name(check)), dpi=120)
    plt.close(fig)


if __name__ == "__main__":
    main()
