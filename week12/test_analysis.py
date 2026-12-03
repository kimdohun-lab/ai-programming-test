from pathlib import Path

import pandas as pd

from analysis import 정제


DATA_DIR = Path(__file__).resolve().parent
scores_df = pd.read_csv(DATA_DIR / "scores_2026.csv")
mini_df = pd.read_csv(DATA_DIR / "mini.csv")

cleaned_scores = 정제(scores_df)
cleaned_mini = 정제(mini_df)


def test_scores_2026_has_100_cleaned_rows():
    assert len(cleaned_scores) == 100


def test_cleaned_scores_have_only_two_classes():
    assert set(cleaned_scores["반"].unique()) == {"1반", "2반"}


def test_class_score_totals_equal_overall_total():
    class_total = cleaned_scores.groupby("반")["점수"].sum().sum()
    overall_total = cleaned_scores["점수"].sum()
    assert class_total == overall_total


def test_cleaned_mini_first_class_average_is_80():
    first_class_average = cleaned_mini.groupby("반")["점수"].mean().loc["1반"]
    assert first_class_average == 80.0