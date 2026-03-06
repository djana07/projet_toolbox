import streamlit as st

def app(api_url):
    st.header("Saisie de données")
    name = st.text_input("Nom")
    value = st.number_input("Valeur", 0.0)
    if st.button("Envoyer"):
        import requests
        r = requests.post(f"{api_url}/data", json={"name": name, "value": value})
        if r.status_code == 200:
            st.success("Donnée enregistrée !")
        else:
            st.error("Erreur lors de l'enregistrement")