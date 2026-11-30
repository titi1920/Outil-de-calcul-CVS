import streamlit as st
from calculs import calcul_deltapv100
from utils import widget_persistant, bouton_export_txt

st.header("Delta p d'une vanne")
nom_affaire = widget_persistant(st.text_input, "Nom du chantier :", "autorite_nom_affaire", "")
nom_reseau = widget_persistant(st.text_input, "Nom du réseau :", "delta_p_vanne_nom_reseau", "")
st.subheader("Calcul du delta p avec le débit et le kvs")

kvs = widget_persistant(st.number_input, "KVS (m³/h)", "delta_p_vanne_kvs", 4.0, step=1.0, format="%.0f")
debit_m3_h = widget_persistant(st.number_input, "Débit (m³/h)", "delta_p_vanne_debit_m3_h", 0.8, step=0.001, format="%.3f")

if kvs > 0:
    delta_p = calcul_deltapv100(debit_m3_h, kvs)
    st.metric("delta_p => (débit en m³/h / kvs)² x 100 :", f"{delta_p:.2f} kPa")  

else:
    st.error("Le KVS doit être supérieur à 0 !")

bouton_export_txt(
    "Delta_P_vanne", nom_affaire, nom_reseau,
    entrees={
        "KVS (m³/h)": kvs,
        "Débit (m³/h)": f"{debit_m3_h:.3f}",
    },
    resultats={
        "delta_p (kPa)": f"{delta_p:.3f}",
    },
)