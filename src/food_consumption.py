"""Mean vs. median food consumption in the USA.

Compares the two measures of center across food categories. The mean is much
higher than the median because a few categories have very large values.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "food_consumption.csv"


def main():
    food_consumption = pd.read_csv(DATA_PATH)

    # Keep only the rows for the USA
    usa_consumption = food_consumption[food_consumption["country"] == "USA"]

    print("USA food consumption per category (kg per person per year)")
    print(f"  Mean:   {np.mean(usa_consumption['consumption']):.2f}")
    print(f"  Median: {np.median(usa_consumption['consumption']):.2f}")


if __name__ == "__main__":
    main()
