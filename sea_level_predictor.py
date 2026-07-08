import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    result = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_pred = pd.Series(range(1880, 2051))
    y_pred = result.slope * x_pred + result.intercept
    plt.plot(x_pred, y_pred, color="red")

    # Create second line of best fit using data from 2000 onwards
    df_recent = df[df["Year"] >= 2000]
    result_recent = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )
    x_recent = pd.Series(range(2000, 2051))
    y_recent = result_recent.slope * x_recent + result_recent.intercept
    plt.plot(x_recent, y_recent, color="green")

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save plot and return
    plt.savefig("sea_level_plot.png")
    return plt.gca()
