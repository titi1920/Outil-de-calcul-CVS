import streamlit as st
from calculs import calcul_ven_debit_par_local_avec_surface, M3_H_PAR_M2
from utils import widget_persistant, bouton_export_txt

st.header("Débit par m²")
nom_affaire = widget_persistant(st.text_input, "Nom du chantier :", "debit_m2_nom_affaire", "")
nom_reseau = widget_persistant(st.text_input, "Nom du local :", "debit_m2_nom_reseau", "")
st.subheader("Débit par surface et type de local")

debit_m2 = widget_persistant(st.selectbox, "Débit par m²", "debit_m2_debit_m2", list(M3_H_PAR_M2.keys())[0], options=list(M3_H_PAR_M2.keys()))
surface_local = widget_persistant(st.number_input, "surface en m²", "debit_m2_surface_local", 100.0, format="%.1f")

if surface_local >= 0:
    debit = calcul_ven_debit_par_local_avec_surface(debit_m2, surface_local)
    st.metric("Débit =", f"{debit:.0f} m³/h")
else:
    st.error("La surface doit être supérieure à 0")
    
bouton_export_txt(
    "Débit_par_m²", nom_affaire, nom_reseau,
    entrees={
        "Débit par m²": debit_m2,
        "Surface local (m²)": f"{surface_local:.1f}",
    },
    resultats={
        "Besoin en ventilation (m³/h)": f"{debit:.0f}",
    },
)