"""Distribution of CO2 emissions from rice consumption.

Plots a histogram and compares the mean with the median. The distribution is
right-skewed, so the median describes a typical country better than the mean.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "food_consumption.csv"
IMAGE_PATH = PROJECT_DIR / "images" / "rice_co2_histogram.png"


def main():
    food_consumption = pd.read_csv(DATA_PATH)

    # Keep only the rows for rice
    rice_consumption = food_consumption[food_consumption["food_category"] == "rice"]
    co2_emission = rice_consumption["co2_emission"]

    print("CO2 emissions from rice (kg CO2 per person per year)")
    print(f"  Mean:   {co2_emission.mean():.2f}")
    print(f"  Median: {co2_emission.median():.2f}")

    fig, ax = plt.subplots()
    ax.hist(co2_emission, edgecolor="white")
    ax.set_title("CO2 emissions from rice consumption by country")
    ax.set_xlabel("CO2 emissions (kg per person per year)")
    ax.set_ylabel("Number of countries")

    IMAGE_PATH.parent.mkdir(exist_ok=True)
    fig.savefig(IMAGE_PATH, dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
