from pathlib import Path

import pandas as pd
from sklearn.metrics import cohen_kappa_score


def interpret_kappa(kappa: float) -> str:
    if kappa < 0:
        return "worse than chance"
    if kappa < 0.2:
        return "slight agreement"
    if kappa < 0.4:
        return "fair agreement"
    if kappa < 0.6:
        return "moderate agreement"
    if kappa < 0.8:
        return "substantial agreement"
    return "almost perfect agreement"


def main() -> None:
    df = pd.read_csv(Path("phase-b/human_labels.csv"))
    human = df["human_label"].tolist()
    judge = df["judge_label"].tolist()
    labels = sorted(set(human) | set(judge))
    observed = (df["human_label"] == df["judge_label"]).mean()
    kappa = cohen_kappa_score(human, judge, labels=labels)
    expected = (observed - kappa) / (1 - kappa)
    print("labels:", labels)
    print("observed agreement:", round(observed, 2))
    print("expected agreement:", round(expected, 2))
    print("cohen kappa:", round(kappa, 2))
    print("interpretation:", interpret_kappa(kappa))


if __name__ == "__main__":
    main()
