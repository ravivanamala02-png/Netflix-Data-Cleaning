import pandas as pd
df =pd.read_csv("netflix_titles.csv")
print(df.head())

import pandas as pd

df = pd.read_csv("netflix_titles.csv")
print(df.info())

import pandas as pd
df = pd.read_csv("netflix_titles.csv")
print(df.isnull().sum())

import pandas as pd
df = pd.read_csv("netflix_titles.csv")

df["director"] = df["director"].fillna("unknown")
df["cast"] = df["cast"].fillna("unknown")
df["country"]= df["country"].fillna("unknown")
df["date_added"]  = df ["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Not Available")
print(df.isnull().sum())

print("duplicate records:",df.duplicated().sum())

df = df.drop_duplicates()

print("duplicate after cleaning:",df.duplicated().sum())

df["date_added"] = pd.to_datetime(df["date_added"], errors='coerce')

print(df.dtypes)
df.to_csv("netflix_cleaned.csv", index=False)
print("Netflix Dataset Cleaned Successfully")
print("Cleaned Files Saved Successfully")
print("final dataset shape:",df.shape)
print("missing values:", df.isnull().sum().sum())
print("duplicate records:",df.duplicated().sum())
print("\n Movies And Tv Shows") 
print(df["type"].value_counts())
print("\n Top 10 countries")
print(df["country"].value_counts().head(10))
print("\ncontent by release_year")
print(df["release_year"].value_counts().head(10))
print("\n Final missing values:")
print(df.isnull().sum())

df["date_added"] = df["date_added"].fillna(pd.Timestamp("1900-01-01"))
print("Missing values:",df.isnull().sum().sum())

df["date_added"] = df["date_added"].fillna(pd.Timestamp("2025-01-01"))
print("Missing values:",df.isnull().sum().sum())

import matplotlib.pyplot as plt

content_counts = df["type"].value_counts()
plt.bar(content_counts.index, content_counts.values)
plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.show()

import matplotlib.pyplot as plt

top_countries = df["country"].value_counts().head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Netflix Countries")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

year_counts = df["release_year"].value_counts().sort_index().tail(15)

plt.figure(figsize=(10, 5))
plt.plot(year_counts.index, year_counts.values, marker='o')
plt.title("Netflix Title by Release Year")
plt.xlabel("Release of Titles")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("release_year.png", dpi=300, bbox_inches='tight')
plt.show()

known_countries = df[df["country"].str.lower() != "unknown"]["country"]
top_countries = known_countries.value_counts().head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Netflix Countries")
plt.xlabel("Countries")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_countries.png", dpi=300)
plt.show()

known_countries = df[df["country"].str.lower() != "unknown"]["country"]
top_countries = known_countries.value_counts().head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Netflix Countries")
plt.xlabel("Countries")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_countries.png", dpi=300)
plt.show()

content_counts = df["type"].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(content_counts.index, content_counts.values)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.savefig("movies_vs_tv.png", dpi=300)
plt.show()
