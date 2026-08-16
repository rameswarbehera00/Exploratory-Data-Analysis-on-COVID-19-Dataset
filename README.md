# 🦠 Exploratory Data Analysis on COVID-19 Dataset

An Exploratory Data Analysis (EDA) project using **Python** to analyze and visualize global COVID-19 data. This project was completed as part of **Week 2 – Data Visualization** in Data Science with Python.

The project focuses on using **Pandas, Matplotlib, and Seaborn** to understand COVID-19 trends, compare countries, analyze correlations, and visualize relationships between confirmed cases and deaths.

---

## 📌 Project Objective

The main objective of this project is to practice data visualization techniques using Python and extract meaningful insights from a COVID-19 dataset.

The project covers:

* Global COVID-19 case trends over time
* Comparison of the top 5 countries by confirmed cases
* Correlation between COVID-19 statistics
* Relationship between confirmed cases and deaths

---

## 📂 Dataset

The primary dataset used in this project is:

`covid_19_clean_complete.csv`

### Dataset Columns

| Column           | Description                                   |
| ---------------- | --------------------------------------------- |
| `Province/State` | Province or state information where available |
| `Country/Region` | Country or region name                        |
| `Lat`            | Latitude                                      |
| `Long`           | Longitude                                     |
| `Date`           | Date of the COVID-19 record                   |
| `Confirmed`      | Confirmed COVID-19 cases                      |
| `Deaths`         | COVID-19 deaths                               |
| `Recovered`      | Recovered cases                               |
| `Active`         | Active COVID-19 cases                         |
| `WHO Region`     | WHO geographical region                       |

The dataset contains **49,068 records and 10 columns**.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas** – Data loading, cleaning, grouping, and analysis
* **Matplotlib** – Data visualization
* **Seaborn** – Statistical visualization and correlation heatmap

---

## 📊 Visualizations

### 1. Global COVID-19 Confirmed Cases Over Time

A line graph is used to visualize the growth of cumulative confirmed COVID-19 cases globally over time.

**Technique used:**

```python
df.groupby("Date")["Confirmed"].sum()
```

This groups the records by date and calculates the total confirmed cases for each date.

---

### 2. Top 5 Countries by Confirmed Cases

A bar chart is used to compare the five countries with the highest confirmed COVID-19 cases in the dataset.

For cumulative confirmed cases, the maximum recorded value for each country is used rather than summing the values across dates.

**Technique used:**

```python
df.groupby("Country/Region")["Confirmed"].max()
```

The top five countries identified from the dataset are:

1. United States
2. Brazil
3. India
4. Russia
5. South Africa

---

### 3. COVID-19 Correlation Heatmap

A Seaborn heatmap is used to examine correlations between:

* Confirmed Cases
* Deaths
* Recovered
* Active Cases

**Correlation calculation:**

```python
df[["Confirmed", "Deaths", "Recovered", "Active"]].corr()
```

The heatmap displays the correlation values using color intensity and annotations.

---

### 4. Confirmed Cases vs Deaths

A scatter plot is used to visualize the relationship between confirmed COVID-19 cases and deaths.

The analysis uses the latest available date in the dataset.

**Variables:**

* X-axis → Confirmed Cases
* Y-axis → Deaths

---

## 🔎 Key Observations

### Global Trend

The global confirmed COVID-19 cases increased significantly throughout the period covered by the dataset, showing a clear upward cumulative trend.

### Top 5 Countries

The United States had the highest recorded number of confirmed cases in the dataset, followed by Brazil, India, Russia, and South Africa.

### Correlation

The selected COVID-19 variables show strong positive correlations with each other. In particular, confirmed cases and active cases show a very strong positive relationship in the dataset.

### Confirmed Cases vs Deaths

The scatter plot shows a positive relationship between confirmed cases and deaths. Countries with higher numbers of confirmed cases generally also show higher numbers of deaths.

---

## 📁 Project Structure

```text
Exploratory-Data-Analysis-on-COVID-19-Dataset/
│
├── archive/
│   ├── covid_19_clean_complete.csv
│   ├── country_wise_latest.csv
│   ├── day_wise.csv
│   ├── full_grouped.csv
│   ├── usa_country_wise.csv
│   └── worldometer_data.csv
│
├── Data_Visualization.py
│
└── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Open the project folder

```bash
cd Exploratory-Data-Analysis-on-COVID-19-Dataset
```

### 3. Install the required libraries

```bash
pip install pandas matplotlib seaborn
```

### 4. Run the Python program

```bash
python Data_Visualization.py
```

The program will generate the four visualizations sequentially.

---

## 📈 Project Tasks Completed

* [x] Load COVID-19 dataset
* [x] Inspect dataset structure
* [x] Convert date column to datetime
* [x] Analyze missing values
* [x] Plot global COVID-19 case trends
* [x] Compare top 5 countries
* [x] Add case values to the bar chart
* [x] Create correlation heatmap
* [x] Create confirmed cases vs deaths scatter plot

---

## 🎓 Learning Outcomes

Through this project, I practiced:

* Reading CSV files using Pandas
* Inspecting DataFrames
* Converting columns to datetime
* Grouping and aggregating data
* Sorting and selecting top records
* Creating line charts
* Creating bar charts
* Creating scatter plots
* Creating correlation heatmaps
* Using Matplotlib and Seaborn
* Interpreting basic relationships in data

---

## 👨‍💻 Author

**Rameswar Behera**

B.Tech Computer Science Engineering
Data Science with Python – Week 2

---

## 📄 Project Status

**Completed ✅**

This project was developed as a practical exercise in **Data Visualization and Exploratory Data Analysis with Python**.
