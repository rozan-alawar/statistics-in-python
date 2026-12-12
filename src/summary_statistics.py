"""Summary statistics for mammal sleep data.

Measures the center (mean, median) and spread (variance, standard deviation,
mean absolute deviation, quartiles) of total daily sleep. The variance is
calculated step by step first, then checked against NumPy.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "msleep.csv"


def manual_variance(values):
    """Calculate the sample variance step by step."""
    # 1. Distance of each value from the mean
    distances = values - np.mean(values)

    # 2. Square the distances so negatives don't cancel out positives
    squared_distances = distances**2

    # 3. Sum the squared distances
    sum_squared_distances = np.sum(squared_distances)

    # 4. Divide by n - 1 because this is a sample, not the whole population
    return sum_squared_distances / (len(values) - 1)


def mean_absolute_deviation(values):
    """Calculate the average absolute distance from the mean."""
    return np.mean(np.abs(values - np.mean(values)))


def main():
    msleep = pd.read_csv(DATA_PATH)
    sleep_total = msleep["sleep_total"]

    print("Total sleep per day (hours)")

    print("\nCenter")
    print(f"  Mean:   {np.mean(sleep_total):.2f}")
    print(f"  Median: {np.median(sleep_total):.2f}")

    # ddof=1 gives the sample variance and sample standard deviation
    print("\nSpread")
    print(f"  Variance (step by step):  {manual_variance(sleep_total):.2f}")
    print(f"  Variance (NumPy):         {np.var(sleep_total, ddof=1):.2f}")
    print(f"  Standard deviation:       {np.std(sleep_total, ddof=1):.2f}")
    print(f"  Mean absolute deviation:  {mean_absolute_deviation(sleep_total):.2f}")

    q1, q2, q3 = np.quantile(sleep_total, [0.25, 0.5, 0.75])
    print("\nQuartiles")
    print(f"  Q1: {q1:.2f}")
    print(f"  Q2: {q2:.2f}")
    print(f"  Q3: {q3:.2f}")


if __name__ == "__main__":
    main()
