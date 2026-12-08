"""Score a CSV of payments with the shipped VERITAS model, outside Jupyter.

Usage (from the repository root):

    python scripts/score_csv.py sample_input_10.csv                 # print TransactionID, fraud_score, fraud_flag
    python scripts/score_csv.py sample_input_10.csv -o scores.csv   # write the table to a CSV instead
    python scripts/score_csv.py sample_input_10.csv --actions       # add the Policy B action per payment
    python scripts/score_csv.py my.csv --artifacts path/to/veritas_artifacts

The input is a table of joined, unlabelled payments, in the same format as sample_input_10.csv (any column order,
extra columns ignored, a stray isFraud column is dropped). Rows come back in input order.

Why the notebook cells are executed instead of copied: all scoring code lives in the four "VERITAS library" cells of
VERITAS_Sentinel.ipynb (input hygiene and features, model, business policies, prediction interface). Copying that code
into a .py file would create a second version that can silently drift from the submitted notebook. This script instead
reads those cells from the notebook at run time and executes them, so the command line always runs exactly the
submitted predict_transactions() and recommend_actions(). Library cell 5/5 ("statistical rigour") is analysis only and
is skipped.

If veritas_artifacts/ is missing, veritas_artifacts.zip is extracted into the repository root on first use. Loading
takes about 20 seconds (3 LightGBM boosters and a 120,000-row label-free history).
"""
import argparse
import contextlib
import json
import os
import sys
import zipfile

import pandas as pd

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOK = os.path.join(REPO_ROOT, "VERITAS_Sentinel.ipynb")
DEFAULT_ARTIFACTS = os.path.join(REPO_ROOT, "veritas_artifacts")
ID = "TransactionID"


def ensure_artifacts(artifacts_dir=DEFAULT_ARTIFACTS):
    """Return the artifacts directory, extracting veritas_artifacts.zip into the repo root if needed."""
    artifacts_dir = os.path.abspath(artifacts_dir)
    if not os.path.isfile(os.path.join(artifacts_dir, "model_meta.json")):
        zip_path = os.path.join(REPO_ROOT, "veritas_artifacts.zip")
        if artifacts_dir != DEFAULT_ARTIFACTS or not os.path.isfile(zip_path):
            raise FileNotFoundError(f"model_meta.json not found in {artifacts_dir}")
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(REPO_ROOT)
        if not os.path.isfile(os.path.join(artifacts_dir, "model_meta.json")):
            raise FileNotFoundError(f"{zip_path} did not contain veritas_artifacts/model_meta.json")
    return artifacts_dir


def library_cells(notebook_path=NOTEBOOK):
    """The notebook's four scoring-library code cells, in notebook order."""
    with open(notebook_path, encoding="utf-8") as f:
        nb = json.load(f)
    cells = []
    for cell in nb["cells"]:
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
        if "VERITAS library" in src[:300] and "statistical rigour" not in src:
            cells.append(src)
    assert len(cells) == 4, f"expected 4 VERITAS library cells in {notebook_path}, found {len(cells)}"
    return cells


def load_library(artifacts_dir=DEFAULT_ARTIFACTS, notebook_path=NOTEBOOK):
    """Execute the library cells into one namespace and return it (dict with predict_transactions etc.)."""
    artifacts_dir = ensure_artifacts(artifacts_dir)
    os.environ["VERITAS_ARTIFACTS"] = artifacts_dir        # read by library cell 4/4 at exec time
    ns = {"__name__": "veritas_library"}
    with contextlib.redirect_stdout(sys.stderr):           # keep stdout for the scores table
        for src in library_cells(notebook_path):
            exec(compile(src, notebook_path, "exec"), ns)
    return ns


def score_frame(ns, frame, actions=False):
    """predict_transactions(frame), optionally merged with recommend_actions(frame) on TransactionID."""
    with contextlib.redirect_stdout(sys.stderr):
        out = ns["predict_transactions"](frame)
        if actions and len(out):
            rec = ns["recommend_actions"](frame)
            extra = [c for c in rec.columns if c not in out.columns]
            out = out.merge(rec[[ID] + extra], on=ID, how="left")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="Score a CSV of payments with the shipped VERITAS model.")
    parser.add_argument("input", help="CSV of joined, unlabelled payments")
    parser.add_argument("-o", "--output", help="write the scores to this CSV instead of printing them")
    parser.add_argument("--actions", action="store_true", help="add the Policy B action (approve / verify / review)")
    parser.add_argument("--artifacts", default=DEFAULT_ARTIFACTS, help="directory with model_meta.json etc.")
    args = parser.parse_args(argv)

    frame = pd.read_csv(args.input, low_memory=False)
    ns = load_library(args.artifacts)
    out = score_frame(ns, frame, actions=args.actions)
    if args.output:
        out.to_csv(args.output, index=False)
        print(f"wrote {len(out)} rows to {args.output}", file=sys.stderr)
    else:
        with pd.option_context("display.max_rows", None, "display.width", 200,
                               "display.float_format", "{:.6f}".format):
            print(out.to_string(index=False))
    return out


if __name__ == "__main__":
    main()
