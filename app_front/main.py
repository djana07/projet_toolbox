import streamlit as st
import os
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Toolbox Frontend")

st.title("Toolbox Frontend")

# Navigation
page = st.sidebar.selectbox("Page", ["Saisie", "Affichage"])

if page == "Saisie":
    st.experimental_set_query_params(page="0")
    from pages import _0_insert as insert_page
    insert_page.app(API_URL)
else:
    st.experimental_set_query_params(page="1")
    from pages import _1_read as read_page
    read_page.app(API_URL)