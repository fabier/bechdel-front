import json
from collections import Counter
from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

DATA_FILE = "data/actor_profiles.json"
# Buttons of the page: name -> (TMDB gender codes, singular word)
# Later: add "Directors" or "Studios" here with their own data.
CATEGORIES = {
    "Both": ((1, 2), "actor or actress"),
    "Actors": ((2,), "actor"),
    "Actresses": ((1,), "actress"),
}
DATASET_PASS_RATE = 57.5  # % of the 11,027 rated movies that pass the test

RED, GREEN, INK = "#A3223D", "#326448", "#2B2523"
SCORE_COLORS = ["#A3223D", "#C9604A", "#D9A25B", "#326448"]
SCORE_LABELS = [
    "0 · Fewer than two women",
    "1 · Women don't talk",
    "2 · They talk about a man",
    "3 · Passes the test",
]

st.markdown("""
<style>
[data-testid="stMainBlockContainer"] { max-width: 1150px; }
.movie-label {
    color: #A3223D;
    font: 12px "Courier New", monospace;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-top: 12px;
}
.movie-value { font-size: 15px; line-height: 1.5; }
.id-card {
    background: radial-gradient(ellipse, #FAF5EA, #F4EDDF, #E3D4BC);
    border: 1px solid #E3D4BC;
    border-radius: 5px;
    padding: 15px 20px;
    margin-bottom: 10px;
}
.id-card h2 { margin: 0 0 4px 0; }
.badge {
    display: inline-block;
    border: 1px solid #A3223D;
    color: #A3223D;
    border-radius: 3px;
    padding: 1px 8px;
    font: 12px "Courier New", monospace;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.verdict { font-size: 16px; line-height: 1.6; margin-top: 10px; }
.poster-score { text-align: center; font-size: 13px; margin-top: -6px; }
[data-testid="stImage"] img {
    border-radius: 5px;
    box-shadow: 0 4px 12px #0002;
}
</style>
""", unsafe_allow_html=True)


# Data

@st.cache_data
def load_data(genders):
    with open(DATA_FILE, encoding="utf-8") as f:
        data = json.load(f)
    people = [p for p in data["profiles"] if p["gender"] in genders]
    for p in people:
        p["lead_share"] = p["lead"] / p["movies"]
        p["main_role"] = main_role(p)
    return people, data["movies"]


ROLE_NAMES = {
    "lead": "lead",
    "supporting": "supporting",
    "voice": "voice (dubbing)",
    "uncredited": "uncredited (extra)",
    "unknown": "unknown",
}


def main_role(person):
    """Most frequent kind of role, read from the TMDB character names."""
    types = person.get("role_types") or {}
    if not types:
        return "Role type unknown"
    kind = max(types, key=types.get)
    if kind == "unknown":
        return "Role type unknown"
    return f"Mostly {ROLE_NAMES[kind]} roles"


def role_mix(person):
    """Text like '80% lead · 14% voice (dubbing) · 6% supporting'."""
    types = person.get("role_types") or {}
    total = sum(types.values())
    if not total:
        return "Not available in our data"
    parts = sorted(types.items(), key=lambda item: -item[1])
    return " · ".join(f"{n / total:.0%} {ROLE_NAMES[kind]}" for kind, n in parts)


st.caption("CAST & CREW / ID CARDS")
st.title("ID Cards")

category = st.segmented_control("Show", list(CATEGORIES), default="Both") or "Both"
gender, word = CATEGORIES[category]
people, movies = load_data(gender)
by_id = {p["id"]: p for p in people}
average_rate = sum(p["pass_rate"] for p in people) / len(people)
pass_rank = {
    p["id"]: rank
    for rank, p in enumerate(sorted(people, key=lambda p: -p["pass_rate"]), start=1)
}


# Display helpers

def show_field(label, value):
    st.markdown(f"""
<div class="movie-label">{escape(label)}</div>
<div class="movie-value">{escape(str(value or "Unknown"))}</div>
""", unsafe_allow_html=True)


def small_layout(fig, height=260):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=INK),
        showlegend=False,
    )
    return fig


def chart_gauge(person):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=person["pass_rate"],
        number={"suffix": "%", "font": {"size": 40}},
        title={"text": "Films that pass the test"},
        gauge={
            "axis": {"range": [0, 100], "ticksuffix": "%"},
            "bar": {"color": GREEN if person["pass_rate"] >= average_rate else RED},
            "bgcolor": "#F4EDDF",
            "threshold": {
                "line": {"color": INK, "width": 3},
                "thickness": 0.8,
                "value": average_rate,
            },
        },
    ))
    return small_layout(fig, 250)


def chart_scores(films):
    counts = Counter(movies[imdb]["score"] for imdb in films)
    values = [counts.get(score, 0) for score in range(4)]
    fig = go.Figure(go.Bar(
        x=values,
        y=SCORE_LABELS,
        orientation="h",
        marker_color=SCORE_COLORS,
        text=values,
        textposition="outside",
        hovertemplate="%{y}: %{x} films<extra></extra>",
    ))
    fig.update_layout(title="Bechdel score of the films", xaxis_title="Number of films")
    fig.update_yaxes(autorange="reversed")
    return small_layout(fig)


def chart_genres(films):
    rows = [
        {"genre": genre, "pass": movies[imdb]["score"] == 3}
        for imdb in films
        for genre in movies[imdb]["genres"]
    ]
    table = pd.DataFrame(rows).groupby("genre")["pass"].agg(["mean", "size"])
    table = table[table["size"] >= 3].sort_values("size", ascending=False).head(6)
    table = table.sort_values("mean")
    fig = go.Figure(go.Bar(
        x=table["mean"] * 100,
        y=table.index,
        orientation="h",
        marker_color=[GREEN if v * 100 >= average_rate else RED for v in table["mean"]],
        text=[f"{v:.0%} · {n} films" for v, n in zip(table["mean"], table["size"])],
        textposition="outside",
        hovertemplate="%{y}: %{x:.0f}% pass<extra></extra>",
    ))
    fig.update_layout(title="Pass rate by genre", xaxis_title="Pass rate (%)")
    fig.update_xaxes(range=[0, 135])
    return small_layout(fig, 300)


def chart_lead(person):
    lead = [imdb for imdb, order in person["films"] if order < 5]
    support = [imdb for imdb, order in person["films"] if order >= 5]
    names, rates, sizes = [], [], []
    for name, group in (("Lead role", lead), ("Supporting role", support)):
        if group:
            names.append(name)
            rates.append(100 * sum(movies[i]["score"] == 3 for i in group) / len(group))
            sizes.append(len(group))
    fig = go.Figure(go.Bar(
        x=names,
        y=rates,
        marker_color=[RED, "#D9A25B"][: len(names)],
        text=[f"{r:.0f}% · {n} films" for r, n in zip(rates, sizes)],
        textposition="outside",
        hovertemplate="%{x}: %{y:.0f}% pass<extra></extra>",
    ))
    fig.update_layout(title="Pass rate: lead vs supporting roles", yaxis_title="Pass rate (%)")
    fig.update_yaxes(range=[0, 115])
    return small_layout(fig, 300)


def chart_decades(films):
    table = pd.DataFrame(
        [{"decade": movies[i]["year"] // 10 * 10, "pass": movies[i]["score"] == 3}
         for i in films if movies[i]["year"]]
    ).groupby("decade")["pass"].agg(["mean", "size"])
    fig = go.Figure(go.Bar(
        x=[f"{d}s" for d in table.index],
        y=table["size"],
        marker_color=[GREEN if v * 100 >= average_rate else RED for v in table["mean"]],
        customdata=table["mean"] * 100,
        text=[f"{v:.0%}" for v in table["mean"]],
        textposition="outside",
        hovertemplate="%{x}: %{y} films, %{customdata:.0f}% pass<extra></extra>",
    ))
    fig.update_layout(title="Career by decade (label = pass rate)", yaxis_title="Number of films")
    fig.update_yaxes(range=[0, table["size"].max() * 1.25])
    return small_layout(fig, 280)


def show_poster(column, movie):
    with column:
        if movie["poster"]:
            st.image(movie["poster"], use_container_width=True)
        status = "✓ Pass" if movie["score"] == 3 else "✕ Fail"
        color = GREEN if movie["score"] == 3 else RED
        st.markdown(
            f"<div class='poster-score'><b>{escape(movie['title'])}</b> ({movie['year']})<br>"
            f"<span style='color:{color}'>{status} · {movie['score']}/3</span></div>",
            unsafe_allow_html=True,
        )


def verdict(person):
    gap = person["pass_rate"] - average_rate
    if abs(gap) < 3:
        compare = f"about the same as the average {word}"
    elif gap > 0:
        compare = f"{gap:.0f} points above the average {word}"
    else:
        compare = f"{-gap:.0f} points below the average {word}"
    return (
        f"Of the films <b>{escape(person['name'])}</b> appeared in, "
        f"<b>{person['pass_rate']:.0f}%</b> pass the Bechdel test, {compare} "
        f"({average_rate:.0f}%)."
    )


# Page

st.write(
    f"Do their films pass the Bechdel test? Explore {len(people):,} "
    f"{'actors and actresses' if category == 'Both' else category.lower()} "
    f"who appeared in at least 15 rated films: pick a name in the Top 50 or search for it."
)

# 01 · Top 50

st.divider()
st.caption("01 / TOP 50")
st.subheader("The Top 50")

RANKINGS = {
    "Most films": lambda p: (-p["movies"], p["name"]),
    "Biggest stars": lambda p: (-p["lead"], -p["movies"]),
    "Supporting players": lambda p: (p["main_role"] == "Mostly lead roles", -p["movies"]),
    "Best pass rate": lambda p: (-p["pass_rate"], -p["movies"]),
    "Worst pass rate": lambda p: (p["pass_rate"], -p["movies"]),
}
ranking = st.segmented_control(
    "Rank by", list(RANKINGS), default="Most films",
    help="Biggest stars = most lead roles. Supporting players = people who are mostly in supporting, voice or uncredited roles.",
)
ranking = ranking or "Most films"

top = sorted(people, key=RANKINGS[ranking])[:50]
top_table = pd.DataFrame({
    "Rank": range(1, len(top) + 1),
    "Photo": [p.get("photo", "") for p in top],
    "Name": [p["name"] for p in top],
    "Films": [p["movies"] for p in top],
    "Lead roles": [p["lead"] for p in top],
    "Pass rate": [p["pass_rate"] for p in top],
})

event = st.dataframe(
    top_table,
    hide_index=True,
    use_container_width=True,
    height=400,
    on_select="rerun",
    selection_mode="single-row",
    key=f"top_{gender}_{ranking}",
    column_config={
        "Rank": st.column_config.NumberColumn(width="small"),
        "Photo": st.column_config.ImageColumn("", width="small"),
        "Pass rate": st.column_config.ProgressColumn(
            "Pass rate", min_value=0, max_value=100, format="%.0f%%"
        ),
    },
)
st.caption("Click a row to open the ID card. Lead role = one of the first 5 names of the cast.")

# 02 · Search

st.divider()
st.caption("02 / IDENTITY CARD")
st.subheader(f"Find an {word}")

ordered = sorted(people, key=lambda p: -p["movies"])
labels = {p["id"]: f"{p['name']} ({p['movies']} films)" for p in ordered}

rows = event.selection.rows
if rows:
    picked = top[rows[0]]["id"]
    if st.session_state.get("last_table_pick") != (gender, ranking, picked):
        st.session_state["last_table_pick"] = (gender, ranking, picked)
        st.session_state[f"person_{gender}"] = picked

actor_id = st.selectbox(
    "Search by name",
    options=[p["id"] for p in ordered],
    format_func=labels.get,
    key=f"person_{gender}",
    placeholder="Type a name...",
)

if actor_id is None:
    st.stop()

person = by_id[actor_id]
films = [imdb for imdb, _ in person["films"]]
famous = sorted(films, key=lambda i: -movies[i]["votes"])
directors = Counter(movies[i]["director"] for i in films if movies[i]["director"])
women = [movies[i]["women_top5"] for i in films if movies[i]["women_top5"] is not None]

# Identity card

left, right = st.columns([1, 2.2])

with left:
    poster = next((movies[i]["poster"] for i in famous if movies[i]["poster"]), "")
    if person.get("photo"):
        st.image(person["photo"], use_container_width=True)
        st.caption(person["name"])
    elif poster:
        st.image(poster, use_container_width=True)
        st.caption(f"Best known for: {movies[famous[0]]['title']}")

with right:
    st.markdown(f"""
<div class="id-card">
    <div class="movie-label">Identity card · #{pass_rank[actor_id]} of {len(people):,} for pass rate</div>
    <h2>{escape(person['name'])}</h2>
    <span class="badge">{person['main_role']}</span>
    <div class="verdict">{verdict(person)}</div>
</div>
""", unsafe_allow_html=True)

    show_field("Type of roles", role_mix(person))
    show_field("Example characters", ", ".join(person.get("examples") or [])
               or "Not available in our data")
    show_field("In our catalog", f"{person['first_year']}–{person['last_year']} · "
               f"{person['movies']} rated films · {person['lead']} lead roles")
    show_field("Best known for", ", ".join(
        f"{movies[i]['title']} ({movies[i]['year']})" for i in famous[:3]))
    show_field("Favorite director", ", ".join(
        f"{name} ({n} films)" for name, n in directors.most_common(2)))
    show_field("Frequent co-stars", ", ".join(
        f"{name} ({n})" for name, n in person["co_stars"][:4]))

# Key numbers

a, b, c, d = st.columns(4)
a.metric("Pass rate", f"{person['pass_rate']:.0f}%",
         f"{person['pass_rate'] - average_rate:+.0f} pts vs avg {word}")
b.metric("Average score", f"{person['mean_score']:.1f} / 3")
c.metric("Lead roles", f"{person['lead_share']:.0%}")
d.metric("Women in top 5 cast", f"{sum(women) / len(women):.0%}" if women else "–",
         help="Average share of women among the 5 first names of the cast.")

# Charts

st.divider()
st.caption("03 / THE MOVIES")
st.subheader("Behind the numbers")

left, right = st.columns(2)
left.plotly_chart(chart_gauge(person), use_container_width=True)
left.caption(f"Black line = average {word} ({average_rate:.0f}%). "
             f"All rated films: {DATASET_PASS_RATE:.0f}%.")
right.plotly_chart(chart_scores(films), use_container_width=True)

left, right = st.columns(2)
left.plotly_chart(chart_genres(films), use_container_width=True)
right.plotly_chart(chart_lead(person), use_container_width=True)

st.plotly_chart(chart_decades(films), use_container_width=True)

# Posters

st.caption("04 / FILMOGRAPHY")
st.subheader("Best-known films")

for start in (0, 5):
    for column, imdb in zip(st.columns(5), famous[start:start + 5]):
        show_poster(column, movies[imdb])


with st.expander(f"All {person['movies']} rated films"):
    st.dataframe(
        pd.DataFrame([{
            "Year": movies[i]["year"],
            "Title": movies[i]["title"],
            "Genres": ", ".join(movies[i]["genres"]),
            "Role": "Lead" if order < 5 else "Supporting",
            "Bechdel score": movies[i]["score"],
        } for i, order in person["films"]]).sort_values("Year", ascending=False),
        hide_index=True,
        use_container_width=True,
        column_config={
            "Year": st.column_config.NumberColumn(format="%d"),
            "Bechdel score": st.column_config.ProgressColumn(
                min_value=0, max_value=3, format="%d / 3"),
        },
    )
