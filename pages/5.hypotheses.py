import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# -------------------- HYPOTHESES --------------------
# One hypothesis = (title, hypothesis, why we thought so, how we check)

themes = [
    (
        "Time",
        [
            (
                "Pass rate over the years",
                "The share of movies passing the test goes up over the years.",
                "Women are more and more present in front of and behind the camera, "
                "and their representation is more and more discussed.",
                "We compute the pass rate for each decade.",
            ),
            (
                "Big events (WWII, Hays Code, Netflix, #MeToo)",
                "Some big events create peaks in the pass rate.",
                "World War II: men are at the front, so movies talk more about the women who stayed home. "
                "End of the Hays Code (1968): more freedom in the scripts. "
                "Netflix: new producers, maybe more open to diversity. "
                "#MeToo (2017): a strong awakening in the movie industry.",
                "We compare the pass rate before, during and after each period, "
                "and Netflix movies with other recent movies.",
            ),
            (
                "Remakes vs originals",
                "Recent remakes pass the test more than the original movies.",
                "A remake rewrites the story with the eyes of its time, so with more room for female characters.",
                "We find the titles released in several different years, "
                "then compare the first version with the latest one.",
            ),
        ],
    ),
    (
        "Genres",
        [
            (
                "History, war, biopics",
                "History movies, war movies and biopics don't pass the test much.",
                "They often tell the life of kings, generals, soldiers or great men.",
                "We compute the pass rate of each genre and compare it with the average.",
            ),
            (
                "Action, adventure, thriller, crime",
                "Action, adventure, thriller and crime movies don't pass the test much "
                "(70 to 80% of action movies fail).",
                "The heroes are mostly men. These movies are easily seen as “movies for men”.",
                "We compute the pass rate of each genre, and for crime movies, "
                "we look at which criterion they stop at.",
            ),
            (
                "Romcoms and drama",
                "Romantic comedies had bad results in the past and are better since the 2000s. "
                "Drama is one of the genres that passes the most (around 65%).",
                "Romcoms have many female characters, but their conversations are often about a man. "
                "Dramas leave more room for the relationships between characters.",
                "We compute the pass rate of romcoms for each decade, look at which criterion they fail, "
                "and compute the pass rate of dramas.",
            ),
            (
                "Horror, sci-fi, fantasy",
                "Sci-fi and fantasy movies pass quite well, especially the recent ones. "
                "We also wondered where horror stands compared with the average.",
                "Recent sci-fi and fantasy movies put more heroines forward. "
                "In horror, the girl who survives (the “final girl”) and her friends are often at the center of the story.",
                "We compute the pass rate of horror, and of sci-fi and fantasy over time.",
            ),
            (
                "Animation and Disney",
                "Animation is an interesting genre to dig into, "
                "and classic Disney movies probably don't pass the test very well.",
                "In classic Disney movies, the heroine is often the only important woman among male characters, "
                "and her story is about the prince.",
                "We compute the pass rate of animated movies, then of Disney movies, "
                "and compare them with the average.",
            ),
            (
                "Westerns and sport",
                "Westerns (and spaghetti westerns) and sport movies are among the worst genres.",
                "These are very male worlds: cowboys, teams of men, stories of fathers and sons.",
                "We compute the pass rate of each genre and compare it with the average.",
            ),
            (
                "Documentaries",
                "Documentaries are a special case.",
                "The test was made for fiction. A documentary doesn't always have named characters "
                "talking to each other: most of the time, people talk to the camera (interviews).",
                "We compute their pass rate and the share of documentaries "
                "with at least two named women (criterion 1).",
            ),
        ],
    ),
    (
        "Country",
        [
            (
                "Countries and languages",
                "Our data is mostly American, and the spoken language follows the same trends as the country.",
                "The bechdeltest.com website is mostly used by English speakers. "
                "A country and its language share the same movie culture.",
                "We compute the share of American movies, then the pass rate by country and by language "
                "(keeping only those with enough movies).",
            ),
            (
                "Filming location",
                "The filming location has no impact.",
                "The location is mostly a practical choice (costs, sets, funding) made once the script is written. "
                "The characters and dialogues are already set.",
                "We compare movies shot in the United States with movies shot elsewhere.",
            ),
            (
                "Production companies",
                "The size of the production company changes the result of the test.",
                "Big studios bet on “safe” movies for a wide audience, often with a male hero. "
                "Small companies take more risks and tell other stories.",
                "We compare the pass rate of big studios (Warner, Universal, Disney…) with other companies.",
            ),
            (
                "Budget and box office",
                "Big budget movies and box office hits pass the test less.",
                "Blockbusters are often action or superhero movies, with a male hero.",
                "We compute the pass rate by budget range. For the box office, we compare each movie "
                "with the movies released the same year, so inflation doesn't get in the way.",
            ),
        ],
    ),
    (
        "Audience",
        [
            (
                "Ratings",
                "The higher a movie's rating, the less it passes the test.",
                "Many highly rated “great classics” are centered on men.",
                "We compute the pass rate by IMDb rating range, and the correlation between the rating and the test.",
            ),
            (
                "Popularity (number of votes)",
                "The most popular movies (the ones with the most votes) pass the test less.",
                "The most watched movies are often blockbusters and cult movies, mostly led by men.",
                "We compute the pass rate by range of IMDb votes.",
            ),
            (
                "Age rating (MPA)",
                "Movies rated 18+ don't pass the test much.",
                "They are often violent movies (action, war, gangsters).",
                "We compute the pass rate for each rating (G, PG, PG-13, R…).",
            ),
        ],
    ),
    (
        "Crew",
        [
            (
                "Women directors and writers",
                "There are few women directors in our data, "
                "and the pass rate is the same for movies directed by women and by men.",
                "The movie industry is very male. We thought women directors had to adapt to its codes to succeed, "
                "and so made movies quite close to the ones made by men.",
                "We count the movies directed by women and by men, then compare their pass rates "
                "(also by decade, and for writers).",
            ),
            (
                "Women in the cast",
                "The more women in the cast, the more movies pass the test.",
                "More female characters means more chances that two of them talk to each other.",
                "We compute the share of women among the top 10 actors of each movie, then the pass rate by range.",
            ),
            (
                "Actors and actresses",
                "Some actors and actresses are almost always on the same side "
                "(for example Brad Pitt on one side, Kate Winslet on the other). "
                "Isabelle Huppert's movies don't pass the test much.",
                "Actors and actresses often choose the same kind of roles throughout their career.",
                "For each name, we compute the pass rate of the movies where they are among the top 5 billed.",
            ),
        ],
    ),
    (
        "Content",
        [
            (
                "Synopsis and keywords",
                "The synopsis and the keywords say a lot about the result of the test.",
                "If the summary talks about a woman (“she”, “her”) or a female friendship, "
                "the movie has a good chance to pass.",
                "We compare movies whose synopsis contains “she” or “her” with the others, "
                "and compute the pass rate of some keywords.",
            ),
            (
                "Book adaptations",
                "Book adaptations pass the test more.",
                "Novels leave more room for the characters and their relationships.",
                "We compute the pass rate of movies with the keyword “based on novel or book”.",
            ),
            (
                "Duration",
                "The longer the movie, the more chances for two women to talk.",
                "More time means more scenes and more dialogues.",
                "We compute the pass rate by duration range (careful: the duration is in seconds in the dataset).",
            ),
        ],
    ),
]


# -------------------- ANSWERS --------------------
#   "supported"     the data prove us right      -> stamp CASE CLOSED
#   "rejected"      the data prove us wrong      -> stamp CASE CLOSED
#   "inconclusive"  the data can't settle it     -> stamp COLD CASE
# Add an answer with the title of the hypothesis. Hypotheses without an answer are "rejected".
ANSWERS = {
    "Pass rate over the years": "supported",
    "Big events (WWII, Hays Code, Netflix, #MeToo)": "inconclusive",
    "Remakes vs originals": "rejected",
}

# What the visitor clicked, kept between reruns
if "votes" not in st.session_state:
    st.session_state["votes"] = {}       # {title: "supported" or "rejected"}
if "open_file" not in st.session_state:
    st.session_state["open_file"] = 0    # number of the open theme
votes = st.session_state["votes"]


# -------------------- CHARTS --------------------
# Colors of the app (.streamlit/config.toml)
RED = "#A3223D"         # main color
PINK = "#D4A0AA"        # light red
LIGHT = "#F2E5E8"       # very light red
PAPER = "#FAF8F5"       # page background
TEXT = "#171717"        # text
GREY = "#9A9A9A"        # secondary elements

# Same look for every chart
LAYOUT = dict(
    plot_bgcolor=PAPER,
    paper_bgcolor=PAPER,
    font=dict(family="Courier New", color=TEXT),
    hoverlabel=dict(bgcolor="white", font_family="Courier New"),
    yaxis=dict(range=[0, 100], ticksuffix="%", title="Movies passing the test", gridcolor="#E6E0D8"),
    xaxis=dict(title="Release year"),
    showlegend=True,
    # legend under the slicer, in one row
    legend=dict(orientation="h", x=0, y=-0.42, xanchor="left", yanchor="top",
                bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
    height=580,
    margin=dict(t=130, b=150),
)


def legend_item(name, color, dash=None, square=False):
    """An item of the legend only (no data): for the bands and lines drawn with add_vrect / add_vline."""
    if square:
        return go.Scatter(x=[None], y=[None], mode="markers", name=name,
                          marker=dict(symbol="square", size=13, color=color))
    return go.Scatter(x=[None], y=[None], mode="lines", name=name,
                      line=dict(color=color, dash=dash, width=2))


def zoom_buttons(periods: dict) -> list:
    """One button per period: it zooms the chart on its years."""
    return [dict(
        type="buttons", direction="right", x=0, y=1.08, xanchor="left", yanchor="bottom",
        bgcolor="white", font=dict(family="Courier New"),
        buttons=[dict(label=name, method="relayout", args=[{"xaxis.range": years}])
                 for name, years in periods.items()],
    )]


def chart_pass_rate(per_year):
    """1.1 Pass rate over the years: one point per year + 5-year trend + average."""
    years = per_year[per_year["movies"] >= 10].copy()          # enough movies to trust the %
    years["smooth"] = years["rate"].rolling(5, center=True, min_periods=3).mean()
    average = (per_year["rate"] * per_year["movies"]).sum() / per_year["movies"].sum()

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=years["year"], y=years["rate"], mode="markers",
        name="Each year (bigger bubble = more movies)",
        marker=dict(color=PINK, size=years["movies"].clip(upper=300) / 20 + 3),
        customdata=years["movies"],
        hovertemplate="<b>%{x}</b><br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=years["year"], y=years["smooth"], mode="lines", name="Trend: average over 5 years",
        line=dict(color=RED, width=3), hoverinfo="skip",
    ))
    fig.add_trace(legend_item(f"Average of all movies: {average:.0f}%", GREY, dash="dash"))
    fig.add_hline(y=average, line_dash="dash", line_color=GREY,
                  annotation_text=f"All movies: {average:.0f}%", annotation_position="top right")

    fig.update_layout(**LAYOUT)
    fig.update_layout(
        title=dict(text="Share of movies passing the test, year by year", y=0.97),
        updatemenus=zoom_buttons({"All": [1919, 2027], "Before 1970": [1919, 1970],
                                  "1970–2000": [1970, 2000], "Since 2000": [2000, 2027]}),
    )
    fig.update_xaxes(rangeslider=dict(visible=True, thickness=0.08, bgcolor=LIGHT))
    return fig


def chart_big_events(per_year):
    """1.2 Big events: the pass rate of each year, with the periods and events on it."""
    fig = go.Figure()

    # Periods (bands) and one-year events (lines)
    fig.add_vrect(x0=1919.5, x1=1933.5, fillcolor=GREY, opacity=0.12, line_width=0,
                  annotation_text="Pre-Code", annotation_position="top left")
    fig.add_vrect(x0=1933.5, x1=1967.5, fillcolor=LIGHT, opacity=0.7, line_width=0, layer="below",
                  annotation_text="Hays Code (1934–1967)", annotation_position="top right")
    fig.add_vrect(x0=1939, x1=1945, fillcolor=GREY, opacity=0.18, line_width=0,
                  annotation_text="WWII", annotation_position="top left")
    fig.add_vline(x=1945.5, line_dash="dash", line_color=TEXT, opacity=0.6,
                  annotation_text="Post-war", annotation_position="bottom right")
    fig.add_vline(x=2015, line_dash="dot", line_color=GREY,
                  annotation_text="1st Netflix movie", annotation_position="bottom left")
    fig.add_vline(x=2017, line_dash="dash", line_color=RED,
                  annotation_text="#MeToo", annotation_position="bottom right")

    fig.add_trace(go.Scatter(
        x=per_year["year"], y=per_year["rate"], mode="lines+markers",
        name="Pass rate of the year (n = number of movies)",
        line=dict(color=RED, width=2.2), marker=dict(color=RED, size=7),
        hovertemplate="<b>%{x}</b><br>%{y:.0f}% pass the test<extra></extra>",
    ))

    # Legend of the bands and lines
    fig.add_trace(legend_item("Hays Code (1934–1967)", LIGHT, square=True))
    fig.add_trace(legend_item("WWII (1939–1945)", "#D9D2D0", square=True))
    fig.add_trace(legend_item("Pre-Code (before 1934)", "#ECEAE6", square=True))
    fig.add_trace(legend_item("1st Netflix movie (2015)", GREY, dash="dot"))
    fig.add_trace(legend_item("#MeToo (2017)", RED, dash="dash"))

    # % and number of movies on each point, above and below in turn so they don't overlap
    for i, row in enumerate(per_year.itertuples()):
        fig.add_annotation(
            x=row.year, y=row.rate, text=f"<b>{row.rate:.0f}%</b><br>(n={row.movies})",
            showarrow=False, yshift=20 if i % 2 == 0 else -22, font=dict(size=9, color="#333333"),
        )

    fig.update_layout(**LAYOUT)
    fig.update_layout(
        title=dict(text="Pass rate around the big events", y=0.97),
        updatemenus=zoom_buttons({"WWII": [1933.5, 1955.5], "End of the Hays Code": [1957.5, 1980.5],
                                  "Netflix & #MeToo": [2007.5, 2026.5]}),
    )
    fig.update_xaxes(range=[1933.5, 1955.5], dtick=2,
                     rangeslider=dict(visible=True, thickness=0.08, bgcolor=LIGHT))
    return fig

def chart_remakes(pairs):
    """1.3 Remakes vs originals: one line per remake, from the original to the remake."""
    # One line per remake: from the year of the original (left) to the year of the remake (right).
    # The color says what happens to the result.
    # Click an item of the legend to hide or show its remakes.
    colors = {
        "Only the remake passes": RED,
        "Both pass": PINK,
        "Both fail": GREY,
        "Only the original passes": TEXT,
    }
    pairs = pairs.sort_values("remake_year").reset_index(drop=True)

    fig = go.Figure()
    for name, color in colors.items():
        part = pairs[pairs["outcome"] == name]
        # x = [original year, remake year, None] for each pair: None cuts the line between two pairs
        x, y, hover = [], [], []
        for i, row in part.iterrows():
            text = (f"<b>{row['title']}</b><br>Original ({row['original_year']}): "
                    f"{'passes' if row['original_pass'] else 'fails'}<br>Remake ({row['remake_year']}): "
                    f"{'passes' if row['remake_pass'] else 'fails'}")
            x += [row["original_year"], row["remake_year"], None]
            y += [i, i, None]
            hover += [text, text, None]
        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode="lines+markers",
            name=f"{name} ({len(part)})",                  # text in the legend, with the number of remakes
            line=dict(color=color, width=2),
            marker=dict(color=color, size=7),
            text=hover,
            hovertemplate="%{text}<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text=f"{len(pairs)} movies and their remake", y=0.98),
        xaxis=dict(title="Release year (left dot = original, right dot = remake)", gridcolor="#E6E0D8"),
        yaxis=dict(visible=False),                     # one row per remake: no need for an axis
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=750,
        margin=dict(t=110),
    )
    return fig

@st.cache_data
def load_pass_rate_per_year():
    """Pass rate and number of movies of each year since 1920 (made in the notebook)."""
    return pd.read_json("data/pass_rate_per_year.json")


per_year = load_pass_rate_per_year()

@st.cache_data
def load_remakes():
    """Each remake with its original, and if they pass the test (made in the notebook)."""
    return pd.read_json("data/remakes.json")


pairs = load_remakes()

# -------------------- EVIDENCE --------------------
EVIDENCE = {
    "Pass rate over the years": (
        "Supported, but slowly. From the 1930s to the 1970s, the pass rate stays around 45 to 50%. "
        "It only starts to rise in the 1980s: 52% in the 1980s, 59% in the 2000s and 68% in the 2020s.",
        [chart_pass_rate(per_year)],
    ),
    "Big events (WWII, Hays Code, Netflix, #MeToo)": (
        "Only partly. WWII does create a peak: 71% of the movies of 1945 pass, then only 41% in 1946. "
        "The end of the Hays Code in 1968 changes nothing (48% during the code, 45% from 1968 to 1980). "
        "After #MeToo, the rate goes from 62% (2010–2016) to 68% (2018–2026), but it was already going up. "
        "And with only 58 Netflix movies in our data, we can't conclude for Netflix.",
        [chart_big_events(per_year)],
    ),
        "Remakes vs originals": (
        "Not really. In 56 of the 77 pairs, the remake keeps the result of its original. "
        "12 remakes pass where the original failed, but 9 do the opposite: "
        "in the end, 66% of the remakes pass, against 62% of the originals.",
        [chart_remakes(pairs)],
    ),
}

# -------------------- STYLE --------------------
MAROON = "#6B2A33"
KRAFT = "#C9B48E"

STYLE = """
<style>
/* a bit wider than the other pages */
.block-container, [data-testid="stMainBlockContainer"] { max-width: 1150px !important; }

/* old paper background */
[data-testid="stMain"], [data-testid="stHeader"] { background: #EDE4D3 !important; }

/* ---------- header ---------- */
.files-header { position: relative; margin-bottom: 18px; }
.files-header .department {
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 1.05rem;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: #8B7355;
}
.files-header .title {
    margin-top: 6px;
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 4.2rem;
    line-height: 1.05;
    text-transform: uppercase;
    color: #6B2A33;
}
.files-header .subtitle {
    margin-top: 10px;
    padding-bottom: 22px;
    width: 58%;
    border-bottom: 3px solid #B49D78;
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 1.6rem;
    color: #2b211d;
}
.files-header .stamp {
    position: absolute;
    right: 3%;
    bottom: 6px;
    font-size: 1.7rem;
}
.files-intro { margin: 56px 0 22px 0; color: #2b211d; }

/* ---------- rubber stamps ---------- */
.stamp {
    display: inline-block;
    padding: 10px 26px;
    border: 5px solid #8E3B3B;
    border-radius: 3px;
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 1.6rem;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: #8E3B3B;
    transform: rotate(-8deg);
    white-space: nowrap;
    flex-shrink: 0;
}
.stamp.closed { border-color: #3f6b46; color: #3f6b46; }
.stamp.cold { border-color: #4a5d73; color: #4a5d73; }

/* ---------- folder dividers: one per theme ---------- */
.st-key-dividers [data-testid="stHorizontalBlock"] { gap: 10px; }
[class*="st-key-divider-"] button {
    height: 100px;
    margin-bottom: -6px;
    padding-top: 0;
    border: 1px solid #A8916E;
    border-bottom: none;
    border-radius: 10px 0 0 0;
    background: #C9B48E;
    /* folded top right corner */
    clip-path: polygon(0 0, calc(100% - 22px) 0, 100% 22px, 100% 100%, 0 100%);
    transition: background 0.2s;
}
[class*="st-key-divider-"] button p {
    font-family: "Courier New", monospace !important;
    font-weight: 700;
    font-size: 1.45rem;
    color: #2b211d !important;
}
[class*="st-key-divider-"] button:hover { background: #D8C6A4; border-color: #A8916E; }

/* ---------- case files ---------- */
[class*="st-key-case-"] {
    background: #F8F0E3;
    border: 1px solid #C9B48E !important;
    border-radius: 6px !important;
    padding: 30px 32px !important;
    margin-bottom: 16px;
}
[class*="st-key-case-"] p { color: #2b211d; font-size: 1.1rem; }

.case-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    padding-bottom: 22px;
    margin-bottom: 8px;
    border-bottom: 3px solid #B49D78;
}
.case-head .num {
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 1.6rem;
    text-transform: uppercase;
    color: #8B7355;
}
.case-head .name {
    margin-top: 10px;
    font-family: "Courier New", monospace;
    font-weight: 700;
    font-size: 2.7rem;
    line-height: 1.1;
    text-transform: uppercase;
    color: #6B2A33;
}

/* THE HYPOTHESIS, THE MOTIVE, THE INVESTIGATION, THE EVIDENCE */
.section-label {
    margin: 18px 0 -4px 0;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #6B2A33;
}
.case-rule { margin: 24px 0 10px 0; border-top: 1px solid #C9B48E; }

/* SUPPORTED / REJECTED buttons */
[class*="st-key-vote-"] button { height: 72px; border-radius: 6px; }
[class*="st-key-vote-"] button p {
    font-weight: 700;
    font-size: 1.25rem !important;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
[class*="st-key-vote-supported"] button { background: #E6E6DA; border: 1px solid #6E8C68; }
[class*="st-key-vote-supported"] button p { color: #4E6B48 !important; }
[class*="st-key-vote-supported"] button:hover { background: #D7DEC9; border-color: #4E6B48; }
[class*="st-key-vote-rejected"] button { background: #F2DFD7; border: 1px solid #A0484A; }
[class*="st-key-vote-rejected"] button p { color: #8E3B3B !important; }
[class*="st-key-vote-rejected"] button:hover { background: #EBCBC0; border-color: #8E3B3B; }

/* feedback once the visitor has answered */
.feedback { margin-top: 16px; font-weight: 700; font-size: 1.1rem; }
.feedback.right { color: #4E6B48; }
.feedback.wrong { color: #8E3B3B; }
.evidence-soon {
    margin-top: 10px;
    padding: 26px;
    border: 2px dashed #C9B48E;
    border-radius: 4px;
    text-align: center;
    font-family: "Courier New", monospace;
    font-weight: 700;
    color: #8B7355;
}
</style>
"""


def dividers_css(open_file: int) -> str:
    """The open divider in maroon, with white text, in front of the folder."""
    return (
        f"<style>.st-key-divider-{open_file} button {{ background: {MAROON}; border-color: {MAROON}; }}"
        f".st-key-divider-{open_file} button:hover {{ background: {MAROON}; }}"
        f".st-key-divider-{open_file} button p {{ color: #FFFFFF !important; }}</style>"
    )


# -------------------- CASE FILES --------------------

def verdict(title: str, number: str) -> None:
    """SUPPORTED / REJECTED buttons, then the evidence once the visitor has answered."""
    if title not in votes:
        st.markdown('<div class="case-rule"></div>', unsafe_allow_html=True)
        st.markdown("**What's your verdict, detective?**")
        col_supported, col_rejected = st.columns(2, gap="medium")
        if col_supported.button("Supported", key=f"vote-supported-{number}", width="stretch"):
            votes[title] = "supported"
            st.rerun()
        if col_rejected.button("Rejected", key=f"vote-rejected-{number}", width="stretch"):
            votes[title] = "rejected"
            st.rerun()
        return

    answer = ANSWERS.get(title, "rejected")
    if answer == "inconclusive":
        feedback = '<div class="feedback wrong">The data can\'t settle it: this one stays a cold case.</div>'
    elif votes[title] == answer:
        feedback = f'<div class="feedback right">Good call, detective: the hypothesis is {answer}.</div>'
    else:
        feedback = f'<div class="feedback wrong">Wrong lead, detective: the hypothesis is {answer}.</div>'
    st.markdown(feedback, unsafe_allow_html=True)

    st.markdown('<div class="section-label">The Evidence</div>', unsafe_allow_html=True)
    if title in EVIDENCE:
        text, charts = EVIDENCE[title]
        st.markdown(text)
        for fig in charts:
            st.plotly_chart(fig, width="stretch", theme=None)    # theme=None: keep our colors and fonts
    else:
        st.markdown('<div class="evidence-soon">The evidence (charts) is coming soon.</div>', unsafe_allow_html=True)


def case_file(title: str, hypothesis: str, why: str, how: str, number: str, theme: str) -> None:
    """One hypothesis in its case file."""
    # UNSOLVED until the visitor answers, then CASE CLOSED or COLD CASE
    if title not in votes:
        stamp = '<span class="stamp">Unsolved</span>'
    elif ANSWERS.get(title, "rejected") == "inconclusive":
        stamp = '<span class="stamp cold">Cold case</span>'
    else:
        stamp = '<span class="stamp closed">Case closed</span>'

    # the key gives the container a CSS class, used by the style above
    with st.container(border=True, key=f"case-{number}"):
        st.markdown(
            f'<div class="case-head"><div><div class="num">Case file {number} / {theme}</div>'
            f'<div class="name">{title}</div></div>{stamp}</div>',
            unsafe_allow_html=True,
        )
        for label, text in [("The Hypothesis", hypothesis), ("The Motive", why), ("The Investigation", how)]:
            st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)
            st.markdown(text)
        verdict(title, number)


# -------------------- PAGE --------------------

st.markdown(STYLE, unsafe_allow_html=True)
st.markdown(
    '<div class="files-header">'
    '<div class="department">Department of Cinematic Investigations</div>'
    '<div class="title">The Bechdel Files</div>'
    '<div class="subtitle">A cinematic investigation</div>'
    '<span class="stamp">Confidential</span>'
    "</div>",
    unsafe_allow_html=True,
)
st.markdown(
    '<p class="files-intro">Before examining the evidence, our team formulated a series of hypotheses. '
    "Now it's your turn to investigate. Do the data support our initial suspicions?</p>",
    unsafe_allow_html=True,
)

# The dividers: one per theme. Clicking a divider opens its theme.
with st.container(key="dividers"):
    for k, (column, (name, hypotheses)) in enumerate(zip(st.columns(len(themes)), themes)):
        if column.button(name, key=f"divider-{k}", width="stretch"):
            st.session_state["open_file"] = k
            st.rerun()

open_file = st.session_state["open_file"]
st.markdown(dividers_css(open_file), unsafe_allow_html=True)

# The case files of the open theme, one under the other: 04-A, 04-B, 04-C...
name, hypotheses = themes[open_file]
for h, (title, hypothesis, why, how) in enumerate(hypotheses):
    number = f"{open_file + 1:02d}-{'ABCDEFGH'[h]}"
    case_file(title, hypothesis, why, how, number, name)
