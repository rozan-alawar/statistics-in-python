"""Random sampling with pandas and NumPy.

Draws names with replacement and generates random values from an exponential
distribution. Fixed seeds make the results the same on every run.
"""

import numpy as np
import pandas as pd


def sample_names():
    """Pick two names at random; the same name can be picked twice."""
    names = pd.DataFrame({"Name": ["Brian", "Claire", "Alex", "Dana"]})

    np.random.seed(42)
    return names.sample(n=2, replace=True)


def sample_intervals():
    """Draw 15 values from an exponential distribution with mean 1/40."""
    np.random.seed(64)
    return np.random.exponential(scale=1 / 40, size=15)


def main():
    print("Names sampled with replacement")
    print(sample_names())

    print("\nExponential intervals (mean = 1/40)")
    print(sample_intervals())


if __name__ == "__main__":
    main()
