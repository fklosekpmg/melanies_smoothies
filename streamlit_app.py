import streamlit as st
from snowflake.snowpark.functions import col
cnx = st.connection("snowflake")
session = cnx.session()
df = session.table("SMOOTHIES.PUBLIC.FRUIT_OPTIONS").select(col("FRUIT_NAME"))
st.dataframe(df.to_pandas())
st.success("Datenbankzugriff funktioniert!")
