import streamlit as st

from formatering import tal_med_tecken


def visa(arsdata):
    """Tre rutor: hur många kommuner växer, hur många krymper, vilken växer mest."""
    vaxer = int((arsdata["flyttnetto"] > 0).sum())
    krymper = int((arsdata["flyttnetto"] < 0).sum())
    storst = arsdata.loc[arsdata["flyttnetto"].idxmax()]

    c1, c2, c3 = st.columns(3)
    c1.metric("Kommuner som växer", vaxer)
    c2.metric("Kommuner som krymper", krymper)
    c3.metric("Störst flyttnetto", storst["kommun"], tal_med_tecken(storst["flyttnetto"]))
