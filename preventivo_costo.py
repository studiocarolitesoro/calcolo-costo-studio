import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- CONFIGURAZIONE ---
st.set_page_config(page_title="Simulatore Costo Personale", page_icon="💶")

st.title("💶 Simulatore Costo Aziendale")
st.markdown("Calcola velocemente il costo totale annuo di un dipendente.")

# --- BARRA LATERALE (I PARAMETRI) ---
st.sidebar.header("Parametri del Contratto")

ral = st.sidebar.number_input("Inserisci RAL (Retribuzione Annua Lorda)", min_value=0, value=25000, step=500)
mensilita = st.sidebar.selectbox("Mensilità", [13, 14], index=0)

st.sidebar.markdown("---")
st.sidebar.subheader("Aliquote Stimate (Modificabili)")

# Parametri modificabili dal consulente (o dal cliente esperto)
# Preimpostati su valori medi standard (es. Commercio/Industria)
aliquota_inps = st.sidebar.slider("Aliquota INPS Azienda (%)", 25.0, 35.0, 29.0) / 100
aliquota_inail = st.sidebar.number_input("Premio INAIL (%)", 0.0, 10.0, 0.4) / 100
rateo_tfr = st.sidebar.checkbox("Includi rateo TFR?", value=True)

# --- CALCOLI ---
# 1. Calcolo Contributi
costo_inps = ral * aliquota_inps
costo_inail = ral * aliquota_inail

# 2. Calcolo TFR (RAL / 13.5 circa)
if rateo_tfr:
    costo_tfr = ral / 13.5
else:
    costo_tfr = 0

# 3. Totali
costo_totale_annuo = ral + costo_inps + costo_inail + costo_tfr
costo_mensile = costo_totale_annuo / 12

# --- VISUALIZZAZIONE RISULTATI ---
st.divider()

col1, col2, col3 = st.columns(3)
col1.metric("RAL Inserita", f"€ {ral:,.2f}")
col2.metric("Costo Totale Annuo", f"€ {costo_totale_annuo:,.2f}", delta=f"+ {(costo_totale_annuo-ral):,.2f} oneri")
col3.metric("Costo Medio Mensile", f"€ {costo_mensile:,.2f}")

st.subheader("📊 Dettaglio dei Costi")

# Tabella dettagliata
dati = {
    "Voce di Costo": ["Retribuzione Lorda (RAL)", "Contributi INPS (Carico Azienda)", "Premio INAIL", "TFR (Rateo Annuo)", "TOTALE COSTO AZIENDA"],
    "Importo Annuo (€)": [ral, costo_inps, costo_inail, costo_tfr, costo_totale_annuo],
    "Incidenza %": [
        (ral/costo_totale_annuo)*100, 
        (costo_inps/costo_totale_annuo)*100, 
        (costo_inail/costo_totale_annuo)*100, 
        (costo_tfr/costo_totale_annuo)*100, 
        100
    ]
}
df = pd.DataFrame(dati)

# Formattazione per visualizzare bene i numeri
st.dataframe(
    df.style.format({"Importo Annuo (€)": "{:,.2f}", "Incidenza %": "{:.1f}%"}),
    use_container_width=True,
    hide_index=True
)

# Grafico a Torta (Pie Chart) per far capire quanto pesano le tasse
st.write("---")
st.subheader("Ripartizione del Costo")

labels = ['Stipendio Lordo (RAL)', 'INPS Azienda', 'INAIL', 'TFR']
sizes = [ral, costo_inps, costo_inail, costo_tfr]
colors = ['#66b3ff', '#ff9999', '#99ff99', '#ffcc99']

fig, ax = plt.subplots()
ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors)
ax.axis('equal')  # Assicura che la torta sia tonda

col_grafico1, col_grafico2 = st.columns([2, 1])
with col_grafico1:
    st.pyplot(fig)
with col_grafico2:
    st.info("""
    **Nota per il Cliente:**
    Questo calcolo è una stima basata su aliquote medie. 
    Il costo effettivo può variare in base a sgravi contributivi, inquadramento specifico e CCNL applicato.
    """)