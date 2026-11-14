import streamlit as st

from diagram import stapeldiagram
from installningar import BLA, ORANGE


def visa(ar, arsdata):
    """Två diagram: de tio kommuner som växer mest och de tio som krymper mest."""
    vanster, hoger = st.columns(2)

    with vanster:
        st.subheader(f"10 som växer mest {ar}")
        topp = arsdata.nlargest(10, "flyttnetto")[["kommun", "flyttnetto"]]
        st.altair_chart(stapeldiagram(topp, BLA), width="stretch")

    with hoger:
        st.subheader(f"10 som krymper mest {ar}")
        botten = arsdata.nsmallest(10, "flyttnetto")[["kommun", "flyttnetto"]]
        st.altair_chart(stapeldiagram(botten, ORANGE, storst_forst=False), width="stretch")
