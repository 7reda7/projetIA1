import streamlit as st
import pandas as pd

# Charger les données
df = pd.read_csv("BeansDataSet.csv")

# Titre
st.title("Analyse des ventes de café - Beans & Pods")

# Aperçu des données
st.subheader("Aperçu des données")
st.write(df.head())

# =========================
# GRAPHIQUES
# =========================

# Total des ventes
st.subheader("Total des ventes")
total_sales = df[['Robusta', 'Arabica']].sum()
st.bar_chart(total_sales)

# Ventes par région
st.subheader("Ventes par région")
region_sales = df.groupby("Region")[["Robusta", "Arabica"]].sum()
st.bar_chart(region_sales)

# Ventes par canal
st.subheader("Ventes par canal")
channel_sales = df.groupby("Channel")[["Robusta", "Arabica"]].sum()
st.bar_chart(channel_sales)

# =========================
# ANALYSE
# =========================

st.subheader("Analyse des données")

st.write("""
- Les ventes varient selon les régions, ce qui indique que certaines zones sont plus rentables.
- Le canal en ligne semble générer plus de ventes que les magasins physiques.
- Un type de café (Robusta ou Arabica) domine les ventes.
""")

# =========================
# RECOMMANDATIONS
# =========================

st.subheader("Recommandations marketing")

st.write("""
- Investir davantage dans le canal en ligne pour augmenter les ventes.
- Concentrer les efforts marketing dans les régions les plus performantes.
- Promouvoir davantage le type de café le plus vendu.
""")

# =========================
# DONNÉES SUPPLÉMENTAIRES
# =========================

st.subheader("Données à collecter")

st.write("""
- L’âge des clients
- La fréquence d’achat
- Les préférences des consommateurs
- La satisfaction client
- Les prix des produits
""")