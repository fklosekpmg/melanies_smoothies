import streamlit as st

cnx = st.connection("snowflake")

session = cnx.session()

st.success("Snowflake-Verbindung erfolgreich!")
