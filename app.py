import streamlit as st

st.set_page_config(page_title="Outils CVS", page_icon="images/Logo_JM_V21.3.png")
st.logo("images/Logo_JM_V21.3.png")

pages = {
    "ACCUEIL 🏠": [
        st.Page("pages/accueil.py", title="- Accueil"),
    ],
    "CHAUFFAGE 🔥️": [
        st.Page("pages/chauffage_puissance.py", title="- Débit / Puissance / Delta t"),
        st.Page("pages/chauffage_dilatation.py", title="- Dilatation linéique"),
        st.Page("pages/chauffage_autorite.py", title="- Autorité d'une vanne"),
        st.Page("pages/chauffage_delta_p_vanne.py", title="- Delta p avec débit et kvs"),
    ],
    "VENTILATION 𖣘️": [
        st.Page("pages/ventilation_gaines.py", title="- Taille de gaines"),
        st.Page("pages/ventilation_grilles.py", title="- Taille de grilles"),
        st.Page("pages/ventilation_puissance_batterie_chaud_monobloc.py", title="- Puissance batterie de chaud"),
        st.Page("pages/ventilation_debit_m2.py", title="- Débit par local par m²"),
        st.Page("pages/ventilation_debit_personne.py", title="- Débit par local par personne"),
    ],
    "SANITAIRE 💧": [
        st.Page("pages/sanitaire_puissance_ecs.py", title="- Puissance groupe ECS"),
    ],
}

pg = st.navigation(pages)
pg.run()
