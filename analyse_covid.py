import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv("Coronavirus_Tunisia.csv")

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print(df.head())


cases_per_day = df.groupby("date").size()

plt.figure(figsize=(10,5))
cases_per_day.plot(kind="bar")
plt.title("Nombre de cas COVID-19 par jour (Tunisie)")
plt.xlabel("Date")
plt.ylabel("Nombre de cas")
plt.xticks(rotation=90)
plt.show()

# --- 2. Répartition par situation ---
situation_count = df["situation"].value_counts()

plt.figure(figsize=(6,6))
situation_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Répartition des cas par situation")
plt.ylabel("")
plt.show()

# --- 3. Répartition par sexe ---
gender_count = df["gender"].value_counts()

plt.figure(figsize=(5,5))
gender_count.plot(kind="bar", color=["blue", "pink"])
plt.title("Répartition par sexe")
plt.xlabel("Sexe")
plt.ylabel("Nombre de cas")
plt.show()

# --- 4. Répartition par tranche d’âge ---
df["age"] = pd.to_numeric(df["age"], errors="coerce")
bins = [0,18,30,50,70,100]
labels = ["0-17","18-29","30-49","50-69","70+"]
df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=False)

age_group_count = df["age_group"].value_counts().sort_index()

plt.figure(figsize=(7,5))
age_group_count.plot(kind="bar")
plt.title("Répartition des cas par tranche d'âge")
plt.xlabel("Âge")
plt.ylabel("Nombre de cas")
plt.show()




