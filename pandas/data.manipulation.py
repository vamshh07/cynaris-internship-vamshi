import pandas as pd
import os

df = pd.read_csv("india_states.csv")

print("Shape:", df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nFirst 10 Rows:")
print(df.head(10))

# Filter states with literacy rate above 75%
high_literacy = df[df["Literacy_Rate"] > 75]

print("\nStates with literacy rate above 75%:")
print(high_literacy)

#group by region and calculate the average population
df["Region"] = ["South", "South", "South", "South", "West",
                "South", "West", "North", "North", "East"]

grouped = df.groupby("Region")["Population_2011"].mean()

print("\nAverage population by region:")
print(grouped)

# merge with another dataset containing state capitals
capital_data = pd.DataFrame({
    "State": ["Telangana", "Tamil Nadu", "Karnataka"],
    "Capital": ["Hyderabad", "Chennai", "Bengaluru"]
})

# Merge two datasets
merged = pd.merge(df, capital_data, on="State")

print("\nMerged Data:")
print(merged)

#pivot table to summarize literacy rate by region
pivot = pd.pivot_table(df, values="Population_2011",
                       index="Region", aggfunc="mean")

print("\nPivot Table:")
print(pivot)

df.to_csv("india_states_output.csv", index=False)