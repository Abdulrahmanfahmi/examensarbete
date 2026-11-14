import altair as alt

from installningar import BLA, ORANGE


def stapeldiagram(df, farg, storst_forst=True):
    """Stapeldiagram över kommuner, sorterat efter storlek, med siffror på staplarna."""
    bas = alt.Chart(df).encode(
        x=alt.X("kommun:N", sort="-y" if storst_forst else "y", title=None),
        y=alt.Y("flyttnetto:Q", title="Flyttnetto (personer)"),
        tooltip=["kommun", "flyttnetto"],
    )
    staplar = bas.mark_bar(color=farg)
    siffror = bas.mark_text(
        dy=-6 if storst_forst else 12, color="#cccccc", fontSize=11
    ).encode(text="flyttnetto:Q")
    return staplar + siffror


def linjediagram(kommundata):
    """Linjer för inflyttning och utflyttning per år."""
    lang = kommundata.melt(
        id_vars="ar", value_vars=["inflyttningar", "utflyttningar"],
        var_name="typ", value_name="antal",
    )
    lang["typ"] = lang["typ"].map({"inflyttningar": "Inflyttning", "utflyttningar": "Utflyttning"})
    return (
        alt.Chart(lang)
        .mark_line(point=True)
        .encode(
            x=alt.X("ar:O", title=None),
            y=alt.Y("antal:Q", title="Personer", scale=alt.Scale(zero=False)),
            color=alt.Color(
                "typ:N", title=None,
                scale=alt.Scale(domain=["Inflyttning", "Utflyttning"], range=[BLA, ORANGE]),
            ),
            tooltip=["ar", "typ", "antal"],
        )
    )


def nettodiagram(kommundata):
    """Staplar för flyttnetto per år: blå om positivt, orange om negativt."""
    return (
        alt.Chart(kommundata)
        .mark_bar()
        .encode(
            x=alt.X("ar:O", title=None),
            y=alt.Y("flyttnetto:Q", title="Flyttnetto (personer)"),
            color=alt.condition(
                alt.datum.flyttnetto >= 0, alt.value(BLA), alt.value(ORANGE)
            ),
            tooltip=["ar", "flyttnetto"],
        )
    )
