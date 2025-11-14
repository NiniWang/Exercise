import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/lex.csv")

st.title("Life Expectancy Explorer (Gapminder lex.csv)")

# Convert wide format → long format
df_long = df.melt(
    id_vars=["geo", "name"],       # keep country and code
    var_name="year",               # column created from the wide year columns
    value_name="lifeExp"           # life expectancy values
)

# Convert year from string to integer
df_long["year"] = df_long["year"].astype(int)

# Country selection
country = st.selectbox(
    "Select a country",
    df_long["name"].unique()
)

# Filter
subset = df_long[df_long["name"] == country]

# Plot
fig, ax = plt.subplots()
ax.plot(subset["year"], subset["lifeExp"])
ax.set_xlabel("Year")
ax.set_ylabel("Life Expectancy")
ax.set_title(f"Life Expectancy in {country}")

st.pyplot(fig)

