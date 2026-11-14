import streamlit as st

from databas import hamta
from diagram import linjediagram, nettodiagram
from formatering import tal


def visa():
    """Välj en kommun och se hur flyttningarna utvecklats år för år."""
    st.header("En kommun över tid")

    kommuner = hamta("SELECT DISTINCT kommun FROM flyttningar ORDER BY kommun")["kommun"].tolist()
    start = kommuner.index("Stockholm") if "Stockholm" in kommuner else 0
    vald = st.selectbox("Välj kommun", kommuner, index=start)

    kommundata = hamta("SELECT * FROM flyttningar WHERE kommun = ? ORDER BY ar", [vald])
    kommundata["ar"] = kommundata["ar"].astype(str)  # så att åren visas som 2015, inte 2 015

    hogst = kommundata.loc[kommundata["flyttnetto"].idxmax()]
    lagst = kommundata.loc[kommundata["flyttnetto"].idxmin()]
    st.markdown(
        f"**{vald}** hade högst flyttnetto **{hogst['ar']}** ({tal(hogst['flyttnetto'])}) "
        f"och lägst **{lagst['ar']}** ({tal(lagst['flyttnetto'])})."
    )

    vanster, hoger = st.columns(2)
    with vanster:
        st.subheader(f"{vald}: inflyttning och utflyttning")
        st.altair_chart(linjediagram(kommundata), width="stretch")
    with hoger:
        st.subheader(f"{vald}: flyttnetto per år")
        st.altair_chart(nettodiagram(kommundata), width="stretch")

    with st.expander("Visa siffrorna"):
        st.dataframe(kommundata, hide_index=True)
