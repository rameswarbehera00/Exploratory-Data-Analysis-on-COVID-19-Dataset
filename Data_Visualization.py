import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('archive/covid_19_clean_complete.csv')
df["Date"] = pd.to_datetime(df["Date"])

def covid_cases_trend():
    df["Date"] = pd.to_datetime(df["Date"])
    daily_cases = df.groupby("Date")["Confirmed"].sum()
    plt.plot(daily_cases.index, daily_cases.values)
    plt.xlabel("Date")
    plt.ylabel("Confirmed Cases")
    plt.title("Global COVID-19 Confirmed Cases Over Time")
    plt.show()

def compare_top_5_countries():
    country_cases = df.groupby("Country/Region")["Confirmed"].max()
    country_cases = country_cases.sort_values(ascending=False)
    top_5 = country_cases.head(5)
    bars = plt.bar(top_5.index, top_5.values)
    plt.bar_label(bars, fmt='%.0f')
    plt.xlabel("Country/Region")
    plt.ylabel("Confirmed Cases")
    plt.title("Top 5 Countries with Highest Confirmed COVID-19 Cases")
    plt.show()

def correlation_heatmap():
    correlation = df[["Confirmed", "Deaths", "Recovered", "Active"]].corr()
    sns.heatmap(correlation, annot=True)
    plt.title("Correlation Heatmap of COVID-19 Data")
    plt.show()

def confirmed_vs_deaths():
    latest_date = df["Date"].max()
    latest_data = df[df["Date"] == latest_date]
    plt.scatter(latest_data["Confirmed"], latest_data["Deaths"])
    plt.xlabel("Confirmed Cases")
    plt.ylabel("Deaths")
    plt.title("Confirmed Cases vs Deaths on {}".format(latest_date.date()))
    plt.show()

print(df.head())
print(df.columns)
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())

confirmed_vs_deaths()
