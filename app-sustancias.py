import streamlit as st
import pandas as pd

ruta = 'data/sustancias_psicoactivas.xlsx'
df = pd.read_excel(ruta)

st.dataframe(df)
##st.text(df.info)
##año_medio = df['SEXO'].mean()

df_sexo = df['SEXO'].value_counts().reset_index()