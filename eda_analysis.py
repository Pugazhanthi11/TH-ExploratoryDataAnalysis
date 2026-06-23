import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_covid_data.csv")

# Basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nSummary Statistics:")
print(df.describe())

# Top 10 countries by cases
top_cases = df[['country', 'cases']].sort_values(
    by='cases',
    ascending=False
).head(10)

# Visualization
plt.figure(figsize=(10,5))
plt.bar(top_cases['country'], top_cases['cases'])
plt.title("Top 10 Countries by COVID Cases")
plt.xlabel("Country")
plt.ylabel("Cases")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("top10_covid_cases.png")

print("\nGraph saved as top10_covid_cases.png")
plt.show()