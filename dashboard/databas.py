import duckdb
import streamlit as st

from installningar import DB_PATH


@st.cache_data
def hamta(sql, params=None):
    """Kör en SQL-fråga mot DuckDB och returnerar en tabell."""
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return con.execute(sql, params or []).df()
    finally:
        con.close()
