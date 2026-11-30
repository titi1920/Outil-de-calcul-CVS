import streamlit as st
from calculs import calcul_ven_debit_par_local_avec_personne, M3_H_PAR_PERSONNE
from utils import widget_persistant, bouton_export_txt

st.header("Débit par personne")
nom_affaire = widget_persistant(st.text_input, "Nom du chantier :", "debit_personne_nom_affaire", "")
nom_reseau = widget_persistant(st.text_input, "Nom du local :", "debit_personne_nom_reseau", "")
st.subheader("Débit par personne et type de local")

debit_personne = widget_persistant(st.selectbox, "Débit par personne", "debit_personne_debit_personne", list(M3_H_PAR_PERSONNE.keys())[0], options=list(M3_H_PAR_PERSONNE.keys()))
nombre_personne = widget_persistant(st.number_input, "Nombre de personne", "debit_personne_nombre_personne", 10.0, format="%.0f")
surface_local = widget_persistant(st.number_input, "surface en m²", "debit_personne_surface_local", 100.0, format="%.1f")

if surface_local >= 0:
    debit = calcul_ven_debit_par_local_avec_personne(debit_personne, nombre_personne)
    st.metric("Débit =", f"{debit:.0f} m³/h")
else:
    st.error("La surface doit être supérieure à 0")

if surface_local >= 0:
    debit_m2 = debit / surface_local
    st.metric("Débit par m² =", f"{debit_m2:.1f} m³/h")
else:
    st.error("La surface doit être supérieure à 0")

bouton_export_txt(
    "Débit_par_personne", nom_affaire, nom_reseau,
    entrees={
        "Débit par personne": debit_personne,
        "Surface local (m²)": f"{surface_local:.1f}",
    },
    resultats={
        "Besoin en ventilation (m³/h)": f"{debit:.0f}",
        "Débit au m²": f"{debit_m2:.1f}",
    },
)
