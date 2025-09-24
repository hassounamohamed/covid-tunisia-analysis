import pandas as pd
import matplotlib.pyplot as plt

# Charger le fichier
df = pd.read_csv("Hospital_beds.csv")

# Vérifier l'aperçu
print(df.head())

# --- 1. Trier les villes par nombre de lits ---
df_sorted = df.sort_values(by="beds", ascending=False)

# --- 2. Graphique en barres ---
plt.figure(figsize=(10,6))
plt.bar(df_sorted["city"], df_sorted["beds"], color="teal")
plt.title("Nombre de lits par ville en Tunisie")
plt.xlabel("Ville")
plt.ylabel("Nombre de lits")
plt.xticks(rotation=45)
plt.show()

# --- 3. Statistiques générales ---
print("\nStatistiques :")
print("Total des lits disponibles :", df["beds"].sum())
print("Moyenne de lits par ville :", df["beds"].mean())
print("Ville avec le plus de lits :", df.loc[df["beds"].idxmax(), "city"])
print("Ville avec le moins de lits :", df.loc[df["beds"].idxmin(), "city"])
