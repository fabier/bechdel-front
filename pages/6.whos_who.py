import json
from collections import Counter
from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

DATA_FILE = "data/actor_profiles.json"
# Tabs of the page: name -> job (the "job" field of the JSON)
TABS = {"Actors & actresses": "actor", "Directors": "director", "Screenwriters": "writer",
        "Producers": "producer", "Studios": "studio"}
# Filter under "The Top 50": label -> (TMDB gender codes, singular word)
FILTERS = {
    "actor": {"Both": ((1, 2), "actor or actress"), "Actors": ((2,), "actor"),
              "Actresses": ((1,), "actress")},
    "director": {"Both": ((1, 2), "director"), "Men": ((2,), "male director"),
                 "Women": ((1,), "female director")},
    "writer": {"Both": ((1, 2), "screenwriter"), "Men": ((2,), "male screenwriter"),
               "Women": ((1,), "female screenwriter")},
    "producer": {"Both": ((1, 2), "producer"), "Men": ((2,), "male producer"),
                 "Women": ((1,), "female producer")},
    "studio": {"All": ((0,), "studio")},      # a studio has no gender: no filter
}
# Texts of the crew tabs (everything except actors)
WOMAN_WRITER = ("woman_writer", "Films with a woman writer",
                "Share of their films with at least one woman in the writing team.")
WOMAN_DIRECTOR = ("woman_director", "Films directed by a woman",
                  "Share of their films with at least one woman director.")
CREW = {
    "director": {"films_of": "the films directed by", "intro": "directors who made at least 5",
                 "co_stars": "Favorite actors", "writers": "Favorite screenwriters",
                 "metric": WOMAN_WRITER},
    "writer": {"films_of": "the films written by", "intro": "screenwriters who wrote at least 5",
               "co_stars": "Favorite directors", "writers": "Frequent co-writers",
               "metric": WOMAN_DIRECTOR, "credits": True},
    "producer": {"films_of": "the films produced by", "intro": "producers of at least 5",
                 "co_stars": "Favorite directors", "writers": "Frequent co-producers",
                 "metric": WOMAN_DIRECTOR},
    "studio": {"films_of": "the films made by", "intro": "production companies with at least 10",
               "co_stars": "Favorite directors", "writers": "Favorite stars",
               "metric": WOMAN_DIRECTOR},
}
DATASET_PASS_RATE = 57.5  # % of the 11,027 rated movies that pass the test

RED, GREEN, INK = "#843449", "#326448", "#2B2523"
SCORE_COLORS = ["#843449", "#C9604A", "#D9A25B", "#326448"]
SCORE_LABELS = [
    "0 · Fewer than two women",
    "1 · Women don't talk",
    "2 · They talk about a man",
    "3 · Passes the test",
]

st.markdown("""
<style>
[data-testid="stMainBlockContainer"] { max-width: 1150px; padding-top: 2.5rem; }

/* old paper background, same as the Investigation page */
[data-testid="stMain"], [data-testid="stHeader"] { background: #EDE4D3 !important; }

/* Key numbers and charts as small paper cards, like the ID card */
[data-testid="stMetric"], [data-testid="stPlotlyChart"] {
    background: radial-gradient(ellipse, #FAF5EA, #F4EDDF, #E3D4BC);
    border: 1px solid #D8C6A4;
    border-radius: 5px;
    box-shadow: 0 6px 16px rgba(60, 40, 20, 0.22), 0 1px 4px rgba(60, 40, 20, 0.15),
                inset 0 0 15px rgba(139, 110, 70, 0.12);
}
[data-testid="stMetric"] { padding: 14px 18px; min-height: 125px; }
[data-testid="stPlotlyChart"] { padding: 0; overflow: visible; }

/* Folder tabs under the title (one per category) */
.st-key-idtabs {
    border-bottom: 4px solid #843449;
    gap: 0;
}
.st-key-idtabs [data-testid="stHorizontalBlock"] { gap: 8px; }
[class*="st-key-idtab-"] button {
    height: 58px;
    margin-bottom: -1px;
    border: 1px solid #C9B48E;
    border-bottom: none;
    border-radius: 10px 10px 0 0;
    background: linear-gradient(#FAF5EA, #F2E9D8);
    transition: background 0.2s;
}
[class*="st-key-idtab-"] button p {
    font-family: "Courier New", monospace !important;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #2B2523 !important;
}
[class*="st-key-idtab-"] button:hover { background: #FAF5EA; border-color: #843449; }
[class*="st-key-idtab-"] button:focus:not(:active) { border-color: #C9B48E; }
.movie-label {
    color: #843449;
    font: 12px "Courier New", monospace;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-top: 12px;
}
.movie-value { font-size: 15px; line-height: 1.5; }
.id-card {
    background: radial-gradient(ellipse, #FAF5EA, #F4EDDF, #E3D4BC);
    border: 1px solid #D8C6A4;
    box-shadow: 0 10px 24px rgba(60, 40, 20, 0.28), 0 2px 6px rgba(60, 40, 20, 0.18),
                inset 0 0 15px rgba(139, 110, 70, 0.12);
    border-radius: 5px;
    padding: 15px 20px;
    margin-bottom: 10px;
}
.id-card h2 { margin: 0 0 4px 0; }
.badge {
    display: inline-block;
    border: 1px solid #843449;
    color: #843449;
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
def load_data(job, genders):
    with open(DATA_FILE, encoding="utf-8") as f:
        data = json.load(f)
    people = [p for p in data["profiles"]
              if p.get("job", "actor") == job and p["gender"] in genders]
    for p in people:
        p["lead_share"] = p["lead"] / p["movies"]
        p["main_role"] = main_role(p) if job == "actor" else main_genre(p, data["movies"])
    return people, data["movies"]


def main_genre(person, movies):
    """For a director: the genre that comes back most often in their films."""
    genres = Counter(g for imdb, _ in person["films"] for g in movies[imdb]["genres"][:1])
    return f"Mostly {genres.most_common(1)[0][0].lower()} films" if genres else "Director"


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
    return " · ".join(f"{n / total:.0%} {ROLE_NAMES.get(kind, kind.lower())}" for kind, n in parts)


st.title("Who's Who")

# Folder tabs: clicking a tab opens its category
names = list(TABS)
st.session_state.setdefault("id_tab", 0)
with st.container(key="idtabs"):
    for k, (column, name) in enumerate(zip(st.columns(len(names)), names)):
        if column.button(name, key=f"idtab-{k}", width="stretch"):
            st.session_state["id_tab"] = k
            st.rerun()
open_tab = min(st.session_state["id_tab"], len(names) - 1)
st.markdown(
    f"<style>.st-key-idtab-{open_tab} button {{ background: #843449; border-color: #843449; }}"
    f".st-key-idtab-{open_tab} button:hover {{ background: #843449; }}"
    f".st-key-idtab-{open_tab} button p {{ color: #FFFFFF !important; }}</style>",
    unsafe_allow_html=True,
)
category = names[open_tab]
job = TABS[category]
is_director = job != "actor"     # crew layout (directors, writers, producers, studios): no lead roles
crew = CREW.get(job, {})
everyone, movies = load_data(job, tuple(g for genders, _ in FILTERS[job].values() for g in genders))
if not everyone:
    st.warning("No data for this tab yet. Run rebuild_actor_profiles.py in your notebook, "
               "then restart the front.")
    st.stop()


# Display helpers

def show_field(label, value, html=False):
    """A small label + its value. html=True: the value is already safe HTML (italic titles)."""
    text = (value or "Unknown") if html else escape(str(value or "Unknown"))
    st.markdown(f"""
<div class="movie-label">{escape(label)}</div>
<div class="movie-value">{text}</div>
""", unsafe_allow_html=True)


def film_title(imdb):
    """Title in italics + year, e.g. <i>Scream</i> (1996)."""
    return f"<i>{escape(movies[imdb]['title'])}</i> ({movies[imdb]['year']})"


def character_html(example):
    """'Miranda Priestly (The Devil Wears Prada)' -> the film title in italics."""
    character, _, title = example.rpartition(" (")
    if not character:
        return escape(example)
    return f"{escape(character)} (<i>{escape(title.rstrip(')'))}</i>)"


def small_layout(fig, height=260):
    fig.update_layout(
        height=height,
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=INK),
        showlegend=False,
    )
    # Dark grid lines, visible on the paper background
    fig.update_xaxes(gridcolor="#C9B48E", zerolinecolor="#A8916E", linecolor="#A8916E")
    fig.update_yaxes(gridcolor="#C9B48E", zerolinecolor="#A8916E", linecolor="#A8916E")
    return fig


def lines_between_bars(fig, n):
    """Horizontal bars: grid lines BETWEEN the bars (not through them), so they never cross the labels."""
    for k in range(n - 1):
        fig.add_hline(y=k + 0.5, line_color="#C9B48E", line_width=1, layer="below")
    fig.update_yaxes(showgrid=False)
    return fig


def paper_table(table):
    """Same paper color as the page for the cells of a table."""
    return table.style.set_properties(**{"background-color": "#F8F0E3", "color": "#2B2523"})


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
    fig.update_xaxes(range=[0, max(values) * 1.15])  # room for the number at the end of the longest bar
    return lines_between_bars(small_layout(fig), len(values))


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
    return lines_between_bars(small_layout(fig, 300), len(table))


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
    fig.update_xaxes(showgrid=False)  # no vertical line through the bars and their labels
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
    fig.update_xaxes(showgrid=False)  # no vertical line through the bars and their labels
    return small_layout(fig, 280)


def show_poster(column, movie):
    with column:
        if movie["poster"]:
            st.image(movie["poster"], use_container_width=True, alt=f"Poster of {movie['title']}")
        status = "✓ Pass" if movie["score"] == 3 else "✕ Fail"
        color = GREEN if movie["score"] == 3 else RED
        st.markdown(
            f"<div class='poster-score'><b><i>{escape(movie['title'])}</i></b> ({movie['year']})<br>"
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
    name = f"<b>{escape(person['name'])}</b>"
    films_of = f"{crew['films_of']} {name}" if is_director else f"the films {name} appeared in"
    return (
        f"Of {films_of}, <b>{person['pass_rate']:.0f}%</b> pass the Bechdel test, "
        f"{compare} ({average_rate:.0f}%)."
    )


# Page

if is_director:
    st.write(
        f"Do their films pass the Bechdel test? Explore {len(everyone):,} {crew['intro']} "
        f"rated films: pick a name in the Top 50 or search for it."
    )
else:
    st.write(
        f"Do their films pass the Bechdel test? Explore {len(everyone):,} actors and actresses "
        f"who appeared in at least 15 rated films: pick a name in the Top 50 or search for it."
    )

# 01 · Top 50

st.divider()
st.caption("01 / TOP 50")
st.subheader("The Top 50")

choices = list(FILTERS[job])
show = choices[0]
if len(choices) > 1:
    show = st.segmented_control("Show", choices, default=choices[0], key=f"show_{job}") or choices[0]
gender, word = FILTERS[job][show]
article = "an" if word[0] in "aeiou" else "a"
people = [p for p in everyone if p["gender"] in gender]
if not people:
    st.info("Nobody in this group yet.")
    st.stop()
by_id = {p["id"]: p for p in people}
average_rate = sum(p["pass_rate"] for p in people) / len(people)
pass_rank = {
    p["id"]: rank
    for rank, p in enumerate(sorted(people, key=lambda p: (-p["pass_rate"], -p["movies"])), start=1)
}

if is_director:
    RANKINGS = {
        "Biggest stars": lambda p: (-p["votes"], -p["movies"]),     # most famous films
        "Most films": lambda p: (-p["movies"], p["name"]),
        "Best pass rate": lambda p: (-p["pass_rate"], -p["movies"]),
        "Worst pass rate": lambda p: (p["pass_rate"], -p["movies"]),
    }
    help_text = "Biggest stars = most votes in total for their films (IMDb + TMDB + MovieLens)."
else:
    RANKINGS = {
        "Biggest stars": lambda p: (-p["lead"], -p["movies"]),
        "Most films": lambda p: (-p["movies"], p["name"]),
        "Supporting players": lambda p: (p["main_role"] == "Mostly lead roles", -p["movies"]),
        "Best pass rate": lambda p: (-p["pass_rate"], -p["movies"]),
        "Worst pass rate": lambda p: (p["pass_rate"], -p["movies"]),
    }
    help_text = ("Biggest stars = most lead roles. Supporting players = people who are "
                 "mostly in supporting, voice or uncredited roles.")
ranking = st.segmented_control(
    "Rank by", list(RANKINGS), default="Biggest stars", help=help_text, key=f"rank_{job}",
)
ranking = ranking or "Biggest stars"

top = sorted(people, key=RANKINGS[ranking])[:50]
top_table = pd.DataFrame({
    "Rank": range(1, len(top) + 1),
    "Photo": [p.get("photo", "") for p in top],
    "Name": [p["name"] for p in top],
    "Films": [p["movies"] for p in top],
    "Lead roles": [p["lead"] for p in top],
    "Pass rate": [p["pass_rate"] for p in top],
})
if is_director:
    top_table = top_table.drop(columns="Lead roles")
if not any(top_table["Photo"]):          # no photos (studios): no empty column
    top_table = top_table.drop(columns="Photo")

event = st.dataframe(
    paper_table(top_table),
    hide_index=True,
    use_container_width=True,
    height=400,
    on_select="rerun",
    selection_mode="single-row",
    key=f"top_{job}_{gender}_{ranking}",
    column_config={
        "Rank": st.column_config.NumberColumn(width="small"),
        "Photo": st.column_config.ImageColumn("", width="small"),
        "Pass rate": st.column_config.ProgressColumn(
            "Pass rate", min_value=0, max_value=100, format="%.0f%%"
        ),
    },
)
st.caption("Click a row to open the ID card."
           + ("" if is_director else " Lead role = one of the first 5 names of the cast."))

# 02 · Search

st.divider()
st.caption("02 / IDENTITY CARD")
st.subheader(f"Find {article} {word}")

ordered = sorted(people, key=lambda p: -p["movies"])
labels = {p["id"]: f"{p['name']} ({p['movies']} films)" for p in ordered}

rows = event.selection.rows
if rows:
    picked = top[rows[0]]["id"]
    if st.session_state.get("last_table_pick") != (job, gender, ranking, picked):
        st.session_state["last_table_pick"] = (job, gender, ranking, picked)
        st.session_state[f"person_{job}_{gender}"] = picked

actor_id = st.selectbox(
    "Search by name",
    options=[p["id"] for p in ordered],
    format_func=labels.get,
    key=f"person_{job}_{gender}",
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
        st.image(person["photo"], use_container_width=True, alt=f"Photo of {person['name']}")
        st.caption(person["name"])
    elif poster:
        st.image(poster, use_container_width=True, alt=f"Poster of {movies[famous[0]]['title']}")
        st.caption(f"Best known for: *{movies[famous[0]]['title']}*")

with right:
    st.markdown(f"""
<div class="id-card">
    <div class="movie-label">Identity card · #{pass_rank[actor_id]} of {len(people):,} for pass rate</div>
    <h2>{escape(person['name'])}</h2>
    <span class="badge">{person['main_role']}</span>
    <div class="verdict">{verdict(person)}</div>
</div>
""", unsafe_allow_html=True)

    if is_director:
        show_field("In our catalog", f"{person['first_year']}–{person['last_year']} · "
                   f"{person['movies']} rated films")
        show_field("Best known for", ", ".join(film_title(i) for i in famous[:3]), html=True)
        if crew.get("credits"):
            show_field("Type of credits", role_mix(person))
        show_field(crew["co_stars"], ", ".join(
            f"{name} ({n} film{'s' if n > 1 else ''})" for name, n in person["co_stars"][:4]))
        show_field(crew["writers"], ", ".join(
            f"{name} ({n} film{'s' if n > 1 else ''})" for name, n in person.get("writers", [])[:3])
            or "Not available in our data")
    else:
        show_field("Type of roles", role_mix(person))
        show_field("Example characters", ", ".join(character_html(e) for e in person.get("examples") or [])
                   or "Not available in our data", html=True)
        show_field("In our catalog", f"{person['first_year']}–{person['last_year']} · "
                   f"{person['movies']} rated films · {person['lead']} lead roles")
        show_field("Best known for", ", ".join(film_title(i) for i in famous[:3]), html=True)
        show_field("Favorite director", ", ".join(
            f"{name} ({n} film{'s' if n > 1 else ''})" for name, n in directors.most_common(2)))
        show_field("Frequent co-stars", ", ".join(
            f"{name} ({n})" for name, n in person["co_stars"][:4]))

# Key numbers

a, b, c, d = st.columns(4)
a.metric("Pass rate", f"{person['pass_rate']:.0f}%",
         f"{person['pass_rate'] - average_rate:+.0f} pts vs avg {word}")
b.metric("Average score", f"{person['mean_score']:.1f} / 3")
if is_director:
    field, label, help_text = crew["metric"]
    known = [movies[i].get(field) for i in films if movies[i].get(field) is not None]
    c.metric(label, f"{sum(known) / len(known):.0%}" if known else "–", help=help_text)
else:
    c.metric("Lead roles", f"{person['lead_share']:.0%}")
d.metric("Women in top 5 cast", f"{sum(women) / len(women):.0%}" if women else "–",
         help="Average share of women among the 5 first names of the cast.")

# Charts

st.divider()
st.caption("03 / THE FILMS")
st.subheader("Behind the numbers")

left, right = st.columns(2)
left.plotly_chart(chart_gauge(person), use_container_width=True)
left.caption(f"Black line = average {word} ({average_rate:.0f}%). "
             f"All rated films: {DATASET_PASS_RATE:.0f}%.")
right.plotly_chart(chart_scores(films), use_container_width=True)

left, right = st.columns(2)
left.plotly_chart(chart_genres(films), use_container_width=True)
if is_director:
    right.plotly_chart(chart_decades(films), use_container_width=True)
else:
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
        paper_table(pd.DataFrame([{
            "Year": movies[i]["year"],
            "Title": movies[i]["title"],
            "Genres": ", ".join(movies[i]["genres"]),
            **({} if is_director else {"Role": "Lead" if order < 5 else "Supporting"}),
            "Bechdel score": movies[i]["score"],
        } for i, order in person["films"]]).sort_values("Year", ascending=False)),
        hide_index=True,
        use_container_width=True,
        column_config={
            "Year": st.column_config.NumberColumn(format="%d"),
            "Bechdel score": st.column_config.ProgressColumn(
                min_value=0, max_value=3, format="%d / 3"),
        },
    )
