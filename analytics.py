# NFL Quarterback Data Analytics
# CMPS360 - Assignment 8 Part 2
# Josh Grenninger

import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).with_name("players.csv"))

df["YardsPerGame"] = df["PassYards"] / df["Games"]

print("NFL Quarterback Performance Analytics")
print("AFC North vs. AFC South")
print("=====================================")

print(df.to_string(index=False))

print("\nOverall Statistics")
print("Total quarterbacks:", len(df))
print("Total passing yards:", df["PassYards"].sum())
print("Total touchdowns:", df["TD"].sum())
print("Total interceptions:", df["INT"].sum())

print("\nPassing Leader:")
print(df.loc[df["PassYards"].idxmax(), "Player"])

print("\nPassing Yards by Division:")
print(df.groupby("Division")["PassYards"].sum())