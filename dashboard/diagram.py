import altair as alt

from installningar import BLA, ORANGE


def stapeldiagram(df, farg, storst_forst=True):
    """Liggande staplar: kommunnamnen står rakt, siffror vid staplarna."""
    lagst = min(float(df["flyttnetto"].min()), 0)
    hogst = max(float(df["flyttnetto"].max()), 0)
    marginal = 0.12 * (hogst - lagst)
    spann = [
        lagst - marginal if lagst < 0 else lagst,
        hogst + marginal if hogst > 0 else hogst,
    ]

    bas = alt.Chart(df).encode(
        y=alt.Y("kommun:N", sort="-x" if storst_forst else "x", title=None),
        x=alt.X(
            "flyttnetto:Q",
            title="Flyttnetto (personer)",
            scale=alt.Scale(domain=spann),
        ),
        tooltip=["kommun", "flyttnetto"],
    )
    staplar = bas.mark_bar(color=farg)
    siffror = bas.mark_text(
        align="left" if storst_forst else "right",
        dx=4 if storst_forst else -4,
        color="#cccccc",
        fontSize=11,
    ).encode(text="flyttnetto:Q")
    return (staplar + siffror).properties(height=300)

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
