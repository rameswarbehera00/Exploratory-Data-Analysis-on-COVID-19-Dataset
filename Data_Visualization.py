import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv('archive/covid_19_clean_complete.csv')

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])


# ==========================================
# 2. DATASET INSPECTION
# ==========================================

print("Dataset Shape:", df.shape)

print("\nDataset Columns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


# ==========================================
# 3. GLOBAL COVID-19 CASES TREND
# ==========================================

def covid_cases_trend():

    daily_cases = df.groupby("Date")["Confirmed"].sum()

    plt.figure(figsize=(10, 6))

    plt.plot(daily_cases.index, daily_cases.values)

    plt.xlabel("Date")
    plt.ylabel("Confirmed Cases")
    plt.title("Global COVID-19 Confirmed Cases Over Time")

    plt.tight_layout()
    plt.show()


# ==========================================
# 4. TOP 5 COUNTRIES
# ==========================================

def compare_top_5_countries():

    country_cases = df.groupby("Country/Region")["Confirmed"].max()

    country_cases = country_cases.sort_values(ascending=False)

    top_5 = country_cases.head(5)

    plt.figure(figsize=(10, 6))

    bars = plt.bar(top_5.index, top_5.values)

    plt.bar_label(bars, fmt='%.0f')

    plt.xlabel("Country/Region")
    plt.ylabel("Confirmed Cases")
    plt.title("Top 5 Countries with Highest Confirmed COVID-19 Cases")

    plt.tight_layout()
    plt.show()


# ==========================================
# 5. CORRELATION HEATMAP
# ==========================================

def correlation_heatmap():

    correlation = df[
        ["Confirmed", "Deaths", "Recovered", "Active"]
    ].corr()

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        correlation,
        annot=True
    )

    plt.title("Correlation Heatmap of COVID-19 Data")

    plt.tight_layout()
    plt.show()


# ==========================================
# 6. CONFIRMED CASES VS DEATHS
# ==========================================

def confirmed_vs_deaths():

    latest_date = df["Date"].max()

    latest_data = df[df["Date"] == latest_date]

    plt.figure(figsize=(10, 6))

    plt.scatter(
        latest_data["Confirmed"],
        latest_data["Deaths"]
    )

    plt.xlabel("Confirmed Cases")
    plt.ylabel("Deaths")

    plt.title(
        "Confirmed Cases vs Deaths on {}".format(
            latest_date.date()
        )
    )

    plt.tight_layout()
    plt.show()


# ==========================================
# 7. RUN ALL VISUALIZATIONS
# ==========================================

covid_cases_trend()

compare_top_5_countries()

correlation_heatmap()

confirmed_vs_deaths()