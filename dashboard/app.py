import streamlit as st

import kommun_over_tid
import nyckeltal
import topplistor
from databas import hamta

st.set_page_config(page_title="Flyttmönster", layout="wide")
st.title("Flyttmönster – flyttningar mellan Sveriges kommuner")
st.caption("Källa: SCB, tabell TAB1212. Inrikes flyttningar, 2015–2024.")


# Välj år och hämta det årets data
ar_lista = hamta("SELECT DISTINCT ar FROM flyttningar ORDER BY ar")["ar"].tolist()
ar = st.selectbox("Välj år", ar_lista, index=len(ar_lista) - 1)
arsdata = hamta("SELECT * FROM flyttningar WHERE ar = ?", [ar])

nyckeltal.visa(arsdata)
topplistor.visa(ar, arsdata)

st.divider()
kommun_over_tid.visa()
