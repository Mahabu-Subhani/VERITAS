"""Regression and contract tests for scripts/score_csv.py (the shipped VERITAS model).

The library is loaded once per module: it takes ~20 s (3 boosters + 120,000-row history).
"""
import json
import os
import sys

import numpy as np
import pandas as pd
import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
import score_csv  # noqa: E402

SAMPLE = os.path.join(REPO_ROOT, "sample_input_10.csv")
ID = "TransactionID"

# notebook Part 7 output for sample_input_10.csv with the shipped model
EXPECTED = {
    3410808: 0.000502, 3412156: 0.000272, 3415461: 0.999665, 3430989: 0.969264, 3432333: 0.986481,
    3452731: 0.999846, 3468450: 0.999483, 3469517: 0.199365, 3475066: 0.176860, 3478272: 0.000475,
}
EXPECTED_FLAG = {3410808: 0, 3412156: 0, 3415461: 1, 3430989: 1, 3432333: 1,
                 3452731: 1, 3468450: 1, 3469517: 0, 3475066: 0, 3478272: 0}


@pytest.fixture(scope="module")
def ns():
    return score_csv.load_library()


@pytest.fixture(scope="module")
def sample():
    return pd.read_csv(SAMPLE)


@pytest.fixture(scope="module")
def scored(ns, sample):
    return score_csv.score_frame(ns, sample)


def as_dict(out):
    return dict(zip(out[ID].astype("int64"), out["fraud_score"].astype(float)))


def test_output_contract(scored, sample):
    assert len(scored) == 10
    assert list(scored[ID]) == list(sample[ID])
    assert scored["fraud_score"].between(0, 1).all()
    assert set(scored["fraud_flag"].unique()) <= {0, 1}


def test_flag_is_score_at_or_above_shipped_threshold(scored):
    with open(os.path.join(REPO_ROOT, "veritas_artifacts", "model_meta.json")) as f:
        threshold = json.load(f)["flag_threshold"]
    expected = (scored["fraud_score"] >= round(threshold, 6)).astype(int)
    assert (scored["fraud_flag"].astype(int) == expected).all()


def test_regression_scores(scored):
    got = as_dict(scored)
    assert set(got) == set(EXPECTED)
    for tid, score in EXPECTED.items():
        assert got[tid] == pytest.approx(score, abs=1e-6), tid
    flags = dict(zip(scored[ID].astype("int64"), scored["fraud_flag"].astype(int)))
    assert flags == EXPECTED_FLAG


def test_shuffle_invariance(ns, sample, scored):
    shuffled = sample.sample(frac=1.0, random_state=0).reset_index(drop=True)
    out = score_csv.score_frame(ns, shuffled)
    assert list(out[ID]) == list(shuffled[ID])
    assert as_dict(out) == as_dict(scored)


def test_prefix_invariance(ns, sample):
    ordered = sample.sort_values(["TransactionDT", ID]).reset_index(drop=True)
    full = as_dict(score_csv.score_frame(ns, ordered))
    prefix = as_dict(score_csv.score_frame(ns, ordered.head(4)))
    assert prefix == {tid: full[tid] for tid in prefix}


def test_stray_label_and_empty_input(ns, sample, scored):
    with_label = sample.copy()
    with_label["isFraud"] = np.arange(len(sample)) % 2
    assert as_dict(score_csv.score_frame(ns, with_label)) == as_dict(scored)
    empty = score_csv.score_frame(ns, sample.iloc[0:0])
    assert len(empty) == 0


def test_actions(ns, sample):
    out = score_csv.score_frame(ns, sample, actions=True)
    assert set(out["action"]) <= {"approve", "verify", "review"}
    actions = dict(zip(out[ID].astype("int64"), out["action"]))
    assert {t for t, a in actions.items() if a == "verify"} == {3432333, 3468450}
    assert all(a == "approve" for t, a in actions.items() if t not in (3432333, 3468450))
