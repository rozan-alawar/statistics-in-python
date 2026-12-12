# Statistics in Python

Practice scripts covering introductory statistics with Python, pandas, NumPy, and Matplotlib. I wrote them while learning statistics on [DataCamp](https://www.datacamp.com/).

## Topics

| Script | What it covers |
| --- | --- |
| [`summary_statistics.py`](src/summary_statistics.py) | Mean, median, variance (step by step and with NumPy), standard deviation, mean absolute deviation, quartiles |
| [`food_consumption.py`](src/food_consumption.py) | Filtering data and comparing mean with median |
| [`rice_histogram.py`](src/rice_histogram.py) | Plotting a histogram and reading a skewed distribution |
| [`random_sampling.py`](src/random_sampling.py) | Sampling with replacement, random seeds, exponential distribution |

## Example: why the median matters

![Histogram of CO2 emissions from rice consumption by country](images/rice_co2_histogram.png)

CO2 emissions from rice are right-skewed: most countries have low values and a few have very high ones. Those few pull the mean (37.59) well above the median (15.20), so the median is a better description of a typical country.

## Getting started

Requires Python 3.10 or newer. From the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/summary_statistics.py
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Data

| File | Contents |
| --- | --- |
| `data/msleep.csv` | Sleep times and body measurements for 83 mammals |
| `data/msleep_insecti.csv` | A small subset of insect-eating mammals (not used by the scripts yet) |
| `data/food_consumption.csv` | Food consumption and CO2 emissions for 130 countries and 11 food categories |
