import streamlit as st

def app(api_url):
    st.header("Affichage des données")
    import requests
    r = requests.get(f"{api_url}/data")
    if r.status_code == 200:
        data = r.json()
        for item in data:
            st.write(f"{item['name']} : {item['value']}")
    else:
        st.error("Impossible de récupérer les données")