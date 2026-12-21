import altair as alt

from installningar import BLA, ORANGE

AR = alt.X("ar:O", title=None, axis=alt.Axis(labelAngle=0))  # årtal rakt
TITEL = "Flyttnetto (personer)"


def stapeldiagram(df, farg):
    """Liggande topplista. Raderna är redan sorterade, så ordningen behålls."""
    v = df["flyttnetto"]
    marg = 0.12 * (v.max() - v.min())
    neg = v.min() < 0
    bas = alt.Chart(df).encode(
        y=alt.Y("kommun:N", sort=None, title=None),
        x=alt.X("flyttnetto:Q", title=TITEL, scale=alt.Scale(
            domain=[min(v.min() - marg, 0), max(v.max() + marg, 0)])),
        tooltip=["kommun", "flyttnetto"],
    )
    siffror = bas.mark_text(
        align="right" if neg else "left", dx=-4 if neg else 4,
        color="#cccccc", fontSize=11,
    ).encode(text="flyttnetto:Q")
    return (bas.mark_bar(color=farg) + siffror).properties(height=300)


def linjediagram(kommundata):
    """Inflyttning och utflyttning per år."""
    df = kommundata.rename(
        columns={"inflyttningar": "Inflyttning", "utflyttningar": "Utflyttning"})
    return (
        alt.Chart(df)
        .transform_fold(["Inflyttning", "Utflyttning"], as_=["typ", "antal"])
        .mark_line(point=True)
        .encode(
            x=AR,
            y=alt.Y("antal:Q", title="Personer", scale=alt.Scale(zero=False)),
            color=alt.Color("typ:N", title=None, scale=alt.Scale(range=[BLA, ORANGE])),
            tooltip=["ar:O", "typ:N", "antal:Q"],
        )
    )


def nettodiagram(kommundata):
    """Flyttnetto per år, liggande: blå åt höger om positivt, orange åt vänster om negativt."""
    return alt.Chart(kommundata).mark_bar().encode(
        y=alt.Y("ar:O", title=None),
        x=alt.X("flyttnetto:Q", title=TITEL),
        color=alt.condition(alt.datum.flyttnetto >= 0, alt.value(BLA), alt.value(ORANGE)),
        tooltip=["ar", "flyttnetto"],
    )