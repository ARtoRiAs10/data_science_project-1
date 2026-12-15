"""Benchmarks — run: PYTHONPATH=src python benchmarks/bench.py
Production models vs dummy baselines (held-out) + per-project runtime."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ds_projects.projects import PROJECTS


def main():
    for name, _lvl, fn in PROJECTS:
        t0 = time.perf_counter()
        r = fn()
        dt = time.perf_counter() - t0
        extra = ""
        if "production" in r and "baseline_dummy" in r and "accuracy" in r["production"]:
            extra = (f"acc {r['production']['accuracy']:.2%} vs dummy {r['baseline_dummy']['accuracy']:.2%} "
                     f"({(r['production']['accuracy']-r['baseline_dummy']['accuracy'])*100:+.2f} pp)")
        elif "model_mae" in r:
            extra = f"MAE {r['model_mae']} vs naive {r['naive_mae']} ({r['improvement_pct']:+.2f}%)"
        elif "production" in r and "baseline_dummy" in r:
            extra = f"r2 {r['production'].get('r2')} vs dummy {r['baseline_dummy'].get('r2')}"
        elif "production" in r:
            extra = f"metrics {r['production']}"
        print(f"{name}: {dt:.3f}s {extra}".rstrip())


if __name__ == "__main__":
    main()
