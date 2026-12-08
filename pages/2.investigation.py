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
                "Pass rate over time",
                "The proportion of films passing the test increases over time.",
                "Women are increasingly present in front of and behind the camera, "
                "and their representation on screen is receiving greater attention.",
                "We calculated the pass rate for each decade.",
            ),
            (
                "Big events (WWII, Hays Code, Netflix, #MeToo)",
                "Some big events create peaks in the pass rate.",
                "World War II: men are at the front, so films portray more women who stayed home. "
                "End of the Hays Code (1968): more freedom in the scripts. "
                "Netflix: new producers, maybe more open to diversity. "
                "#MeToo (2017): a strong awakening in the film industry.",
                "We examined how pass rates vary before, during and after each period. "
                "We also compared Netflix films with other recent films.",
            ),
            (
                "Remakes vs originals",
                "Recent remakes have higher pass rates than the original films.",
                "Remakes often reinterpret the original story to reflect contemporary values, "
                "potentially giving female characters more prominence.",
                "We identified films with multiple versions released in different years, "
                "then compared the earliest version with the most recent one.",
            ),
        ],
    ),
    (
        "Genres",
        [
            (
                "History, war, biopics",
                "Historical films, war films and biopics don't pass the test very often.",
                "They are usually about the lives of kings, generals, soldiers or male historical figures.",
                "We calculate the pass rate of each genre and compare it with the average.",
            ),
            (
                "Action, adventure, thriller, crime",
                "Action, adventure, thriller and crime films don't pass the test very often "
                "(70 to 80% of action films fail).",
                "The heroes are mostly men. These films are easily seen as “masculine”.",
                "We calculate the pass rate of each genre. For crime films, "
                "we also examined which of the Bechdel Test criteria "
                "they most frequently fail to meet.",
            ),
            (
                "Romcoms and drama",
                "Romantic comedies used to perform poorly but have improved since the 2000s. "
                "Drama is one of the genres that passes the test the most often (around 65%).",
                "Romcoms have many female characters, but their conversations are often about a man. "
                "Dramas leave more room for the relationships between characters.",
                "We calculated the pass rate of romcoms for each decade, examined which criterion they most frequently fail to meet, "
                "and calculated the pass rate of dramas.",
            ),
            (
                "Horror, sci-fi, fantasy",
                "Horror films don't pass the test very often. "
                "Sci-fi and fantasy films tend to perform well on the test, particularly in recent years.",
                "In horror, dialogue is often limited: characters spend more time running, hiding and screaming than talking. "
                "Recent sci-fi and fantasy films feature more female protagonists.",
                "We examined which Bechdel Test criteria horror films fail to meet "
                "and examined how pass rates for sci-fi and fantasy films have evolved over time.",
            ),
            (
                "Animation and Disney",
                "Animation is a particularly interesting genre to explore, "
                "as classic Disney films are likely to have low pass rates.",
                "In classic Disney films, the heroine is often surrounded by male characters, "
                "and her storyline tends to revolve around the prince.",
                "We calculated the pass rates for animated films in general and Disney films in particular, "
                "then compared both with the overall average.",
            ),
            (
                "Westerns and sports",
                "Westerns (and spaghetti westerns) and sports films are among the genres with the lowest pass rates. ",
                "These genres often depict male-dominant environments, "
                "with cowboys, men's sports teams and father-son relationships.",
                "We calculated the pass rate of each genre and compared it with the overall average.",
            ),
            (
                "Documentaries",
                "Documentaries pose a unique challenge for the Bechdel Test.",
                "The Bechdel Test was originally designed for fictional narratives. "
                "Documentaries do not always feature named individuals interacting with one another, "
                "as they often rely on interviews and direct-to-camera accounts.",
                "We calculate the pass rate for documentaries and the proportion that meet "
                "the first criterion: featuring at least two named women.",
            ),
        ],
    ),
    (
        "Country",
        [
            (
                "Countries and languages",
                "Our dataset consists predominantly of US films, and we expect similar patterns in pass rates by country of origin and original language.",
                "The bechdeltest.com website is likely to attract a predominantly English-speaking audience. "
                "We also expect pass rates to reflect the cultural context in which films are produced.",
                "We calculated the proportion of US films in our dataset, then compared pass rates by country and original language, "
                "excluding categories with too few films to draw meaningful conclusions.",
            ),
            (
                "Filming location",
                "Filming location is not associated with differences in pass rates.",
                "The filming location is primarily a practical choice influenced by costs, sets, and funding. "
                "The characters and dialogue are generally established before filming begins.",
                "We compared films shot in the United States with movies shot elsewhere.",
            ),
            (
                "Production companies",
                "The size of the production company changes the result of the test.",
                "Major studios bet on “safe” films for a wide audience, often with a male hero. "
                "Small production companies take more risks and tell other stories.",
                "We compared the pass rates of major studios (Warner, Universal, Disney…) with those of smaller production companies.",
            ),
            (
                "Budget and box office",
                "Big-budget films and box office hits are less likely to pass the test.",
                "Blockbusters are often action or superhero films featuring male protagonists.",
                "We calculated the pass rate by budget range. "
                "To account for inflation, we compared each film's box office performance "
                "with that of other films released in the same year.",
            ),
        ],
    ),
    (
        "Audience",
        [
            (
                "Ratings",
                "The higher a film's IMDb rating, the less lilely it is to pass the test.",
                "Many highly rated classics revolve around male characters.",
                "We calculate the pass rate by IMDb rating range "
                "and examined the correlation between IMDb ratings and Bechdel Test scores.",
            ),
            (
                "Popularity (number of votes)",
                "Films with the highest number of IMDb votes are less likely to pass the test.",
                "Popular films are often blockbusters or cult classics featuring male protagonists.",
                "We calculate the pass rate by grouping films according to their number of IMDb votes.",
            ),
            (
                "Age rating (MPA)",
                "Films intended for mature audiences are less likely to pass the test.",
                "These films often feature violence, particularly in the action, war and crime genres.",
                "We calculate the pass rate for each MPA rating (G, PG, PG-13, R and NC-17).",
            ),
        ],
    ),
    (
        "Crew",
        [
            (
                "Women directors and writers",
                "Women directors are underrepresented in our dataset, "
                "and we expect similar pass rates for films directed by women and men.",
                "The film industry has historically been male-dominated. "
                "We assumed that women directors had to conform to established industry norms to succeed, "
                "potentially leading them to make films similar to those directed by men.",
                "We calculated the number of films directed by women and men and compared their pass rates, "
                "both overall and by decade. We applied the same approach to screenwriters.",
            ),
            (
                "Women in the cast",
                "The higher the proportion of women in the cast, the more likely a film is to pass the test.",
                "Having more female characters increases the likelihood of two women interacting on screen.",
                "We calculate the proportion of women among the ten top-billed cast members of each film, "
                "then compared pass rates across different proportion ranges.",

            ),
            (
                "Actors and actresses",
                "Films starring certain actors tend to consistently pass or fail the test "
                "(Brad Pitt and Kate Winslet are contrasting examples). "
                "We expect films starring Isabelle Huppert to have a low pass rate.",
                "Actors and actresses often play similar types of roles throughout their careers.",
                "For each performer, we calculate the pass rate of films "
                "in which they are among the five top-billed cast members.",
            ),
            (
                "Directors",
                "Some directors almost always make movies that pass the test, and others almost never.",
                "A director often tells the same kind of stories, with the same kind of characters, "
                "throughout their career.",
                "For each director with 5 movies or more, we compute the pass rate, "
                "then show the 10 whose movies pass the most and the 10 whose movies pass the least "
                "(one button for men, one for women).",
            ),
        ],
    ),
    (
        "Content",
        [
            (
                "Synopsis and keywords",
                "A film's synopsis and keywords can provide valuable clues as to whether it passes the test.",
                "Films whose synopsis mentions a woman or a friendship between women "
                "are more likely to pass the test.",
                "We compared the pass rates of films whose synopsis contains the pronouns “she” or “her” "
                "with those of other films, and calculated the pass rates associated with selected keywords.",
            ),
            (
                "Book adaptations",
                "Films adapted from books are more likely to pass the test.",
                "Novels often allow for more in-depth exploration of characters and their relationships.",
                "We calculated the pass rate of films tagged with the keyword “based on novel or book”.",
            ),
            (
                "Duration",
                "The longer a film, the more opportunities there are for two women to talk to each other.",
                "A longer runtime allows for more scenes and dialogue, "
                "increasing the likelihood of interactions between female characters.",
                "We calculated the pass rate across different runtime ranges.",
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
    "History, war, biopics": "supported",
    "Action, adventure, thriller, crime": "supported",
    "Romcoms and drama": "rejected",
    "Horror, sci-fi, fantasy": "rejected",
    "Animation and Disney": "rejected",
    "Westerns and sport": "supported",
    "Documentaries": "supported",
    "Countries and languages": "supported",
    "Filming location": "supported",
    "Production companies": "supported",
    "Budget and box office": "supported",
    "Ratings": "supported",
    "Popularity (number of votes)": "supported",
    "Age rating (MPA)": "rejected",
    "Women directors and writers": "rejected",
    "Women in the cast": "supported",
    "Actors and actresses": "supported",
    "Directors": "supported",
    "Synopsis and keywords": "supported",
    "Book adaptations": "rejected",
    "Duration": "rejected",
}

# What the visitor clicked, kept between reruns
if "votes" not in st.session_state:
    st.session_state["votes"] = {}       # {title: "supported" or "rejected"}
if "open_file" not in st.session_state:
    st.session_state["open_file"] = 0    # number of the open theme
votes = st.session_state["votes"]


# -------------------- CHARTS --------------------
# Colors of the app (.streamlit/config.toml)
RED = "#843449"         # main color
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

# The main genres of IMDb (the dataset also has many sub-genres, like "War Epic" or "Teen Horror")
MAIN_GENRES = [
    "Action", "Adventure", "Animation", "Biography", "Comedy", "Crime", "Documentary", "Drama",
    "Family", "Fantasy", "Film-Noir", "History", "Horror", "Music", "Musical", "Mystery",
    "Romance", "Sci-Fi", "Sport", "Thriller", "War", "Western",
]


def chart_genres(genres, highlight, average):
    """Pass rate of each genre. The genres in highlight (the genres of the hypothesis) are in red."""
    shown = genres[genres["genre"].isin(MAIN_GENRES + highlight)].sort_values("rate")
    is_highlight = shown["genre"].isin(highlight)

    fig = go.Figure()

    # One bar per genre: in red for the hypothesis, in pink for the others
    for part, name, color in [
        (shown[~is_highlight], "Other genres", PINK),
        (shown[is_highlight], "Genres of the hypothesis", RED),
    ]:
        fig.add_trace(go.Bar(
            x=part["rate"],
            y=part["genre"],
            orientation="h",                      # horizontal bars: the genre names are easier to read
            name=name,                            # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in part["rate"]],
            textposition="outside",
            customdata=part["movies"],
            hovertemplate="<b>%{y}</b><br>%{x:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))

    # The average of all movies (dashed line) + its line in the legend
    fig.add_vline(x=average, line_dash="dash", line_color=GREY)
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name=f"Average of all movies: {average:.0f}%",
                             line=dict(color=GREY, dash="dash")))

    fig.update_layout(
        title=dict(text="Share of movies passing the test, by genre", y=0.98),
        xaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        # keep the order of the bars (from the lowest to the highest rate)
        yaxis=dict(categoryorder="array", categoryarray=shown["genre"].tolist()),
        barmode="overlay",
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=750,
        margin=dict(t=110, l=160),
    )
    return fig

# One bar per genre, cut in 4 parts: where the movies stop in the test.
# Click an item of the legend to hide or show a part.
STEPS = [
    ("score_0", "Fewer than 2 named women", GREY),
    ("score_1", "2 women, but they don't talk to each other", PINK),
    ("score_2", "They only talk about a man", "#C4697B"),
    ("score_3", "Passes the test", RED),
]


def chart_stops(stops):
    """For a few genres, where the movies stop in the test (one bar per genre, cut in 4 parts)."""
    fig = go.Figure()
    for column, name, color in STEPS:
        fig.add_trace(go.Bar(
            x=stops[column],
            y=stops["genre"],
            orientation="h",
            name=name,                                  # text in the legend
            marker_color=color,
            text=[f"{value:.0f}%" for value in stops[column]],
            textposition="inside",
            insidetextanchor="middle",
            customdata=stops["movies"],
            hovertemplate="<b>%{y}</b> (%{customdata} movies)<br>" + name + ": %{x:.0f}%<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text="Where the movies stop in the test", y=0.98),
        barmode="stack",                                # the 4 parts one after the other, 100% in total
        xaxis=dict(title="Share of the movies", range=[0, 100], ticksuffix="%"),
        yaxis=dict(categoryorder="array", categoryarray=stops["genre"].tolist()[::-1]),   # same order as the table
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom", traceorder="normal"),
        height=480,
        margin=dict(t=140, l=160),
        )
    return fig

def chart_romcom_decades(romcom_decades):
    """2.3 Romantic comedies: pass rate of each decade (bars), compared with all movies (line)."""
    fig = go.Figure()

    # Bars: the romantic comedies of each decade
    fig.add_trace(go.Bar(
        x=romcom_decades["decade"],
        y=romcom_decades["rate"],
        name="Romantic comedies",                       # text in the legend
        marker_color=RED,
        text=[f"{rate:.0f}%" for rate in romcom_decades["rate"]],
        textposition="outside",
        customdata=romcom_decades["movies"],
        hovertemplate="<b>%{x}s</b><br>%{y:.0f}% of romantic comedies pass<br>%{customdata} movies<extra></extra>",
    ))

    # Line: all the movies of each decade, to compare
    fig.add_trace(go.Scatter(
        x=romcom_decades["decade"],
        y=romcom_decades["all_rate"],
        mode="lines+markers",
        name="All movies",
        line=dict(color=GREY, width=2, dash="dash"),
        marker=dict(color=GREY, size=7),
        hovertemplate="<b>%{x}s</b><br>%{y:.0f}% of all movies pass<extra></extra>",
    ))

    fig.update_layout(
        title=dict(text="Romantic comedies passing the test, by decade", y=0.98),
        xaxis=dict(title="Decade", tickvals=romcom_decades["decade"],
                   ticktext=[f"{d}s" for d in romcom_decades["decade"]]),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=500,
        margin=dict(t=110),
    )
    return fig


# One line per genre. Click an item of the legend to hide or show a line.
LINE_COLORS = {"Horror": RED, "Sci-Fi": "#C4697B", "Fantasy": PINK, "All movies": GREY}


def chart_genre_decades(genre_decades):
    """2.4 One line per genre: pass rate for each decade since 1950."""
    fig = go.Figure()
    for genre, color in LINE_COLORS.items():
        part = genre_decades[genre_decades["genre"] == genre]
        fig.add_trace(go.Scatter(
            x=part["decade"],
            y=part["rate"],
            mode="lines+markers",
            name=genre,                                       # text in the legend
            line=dict(color=color, width=3, dash="dash" if genre == "All movies" else "solid"),
            marker=dict(color=color, size=8),
            customdata=part["movies"],
            hovertemplate="<b>" + genre + ", %{x}s</b><br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))

    decades = sorted(genre_decades["decade"].unique())
    fig.update_layout(
        title=dict(text="Horror, sci-fi and fantasy over the decades", y=0.98),
        xaxis=dict(title="Decade", tickvals=decades, ticktext=[f"{d}s" for d in decades]),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        hovermode="x unified",                                # hover a decade = the 4 values at once
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=500,
        margin=dict(t=110),
    )
    return fig

# One dot per Disney movie: its year (x) and the last criterion it passes (y).
# Red = passes the test, grey = fails. Hover a dot to see the title.
SCORE_NAMES = {
    0: "Fewer than 2 named women",
    1: "2 women, but no talk",
    2: "They only talk about a man",
    3: "Passes the test",
}


def chart_disney(disney):
    """2.5 One dot per Disney animated movie: its year and the last criterion it passes."""
    fig = go.Figure()
    for passes, name, color in [(0, "Fails the test", GREY), (1, "Passes the test", RED)]:
        part = disney[disney["bechdel_pass"] == passes]
        fig.add_trace(go.Scatter(
            x=part["year"],
            y=part["score"],
            mode="markers",
            name=name,                                     # text in the legend
            marker=dict(color=color, size=13, line=dict(color="white", width=1)),
            text=part["title"],
            hovertemplate="<b>%{text}</b> (%{x})<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text="Disney animated movies and the test", y=0.98),
        xaxis=dict(title="Release year", gridcolor="#E6E0D8"),
        yaxis=dict(title="", tickvals=list(SCORE_NAMES), ticktext=list(SCORE_NAMES.values()),
                   range=[-0.5, 3.5], gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110, l=200),          # l = room on the left for the names of the criteria
    )

    # Menu to choose a movie: an arrow points to its dot
    buttons = [dict(label="Choose a movie...", method="relayout", args=[{"annotations": []}])]
    for _, movie in disney.sort_values("title").iterrows():
        arrow = dict(
            x=movie["year"], y=movie["score"],
            text=f"<b>{movie['title']}</b> ({movie['year']})<br>{SCORE_NAMES[movie['score']]}",
            showarrow=True, arrowhead=2, arrowcolor=TEXT,
            ax=0, ay=45 if movie["score"] == 3 else -45,      # below the top row, above the others
            bgcolor="white", bordercolor=RED, borderpad=4,
        )
        buttons.append(dict(label=f"{movie['title']} ({movie['year']})", method="relayout",
                            args=[{"annotations": [arrow]}]))
    fig.update_layout(updatemenus=[dict(
        type="dropdown", buttons=buttons, x=1, y=1.02, xanchor="right", yanchor="bottom",
        bgcolor="white", font=dict(family="Courier New"),
    )])
    return fig


def chart_doc_compare(doc_compare):
    """2.7 Pass rate of documentaries and all movies, with and without the movies lacking 2 named women."""
    fig = go.Figure()
    for group, color in [("Documentaries", RED), ("All movies", GREY)]:
        part = doc_compare[doc_compare["group"] == group]
        fig.add_trace(go.Bar(
            x=part["which"],
            y=part["rate"],
            name=group,                                   # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in part["rate"]],
            textposition="outside",
            customdata=part["movies"],
            hovertemplate="<b>" + group + "</b><br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text="Documentaries: once there are 2 named women, they pass", y=0.98),
        barmode="group",                                  # the bars side by side
        xaxis=dict(title=""),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110),
    )
    return fig


def chart_ranking(table, column, highlight, title, highlight_name, others_name="Others"):
    table = table.sort_values("rate")
    is_highlight = table[column].isin(highlight)

    fig = go.Figure()
    for part, name, color in [(table[~is_highlight], others_name, PINK),
                              (table[is_highlight], highlight_name, RED)]:
        fig.add_trace(go.Bar(
            x=part["rate"],
            y=part[column],
            orientation="h",
            name=name,                                # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in part["rate"]],
            textposition="outside",
            customdata=part["movies"],
            hovertemplate="<b>%{y}</b><br>%{x:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))

    # The average of all movies (dashed line) + its line in the legend
    fig.add_vline(x=AVERAGE, line_dash="dash", line_color=GREY)
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name=f"All movies: {AVERAGE:.0f}%",
                             line=dict(color=GREY, dash="dash")))

    fig.update_layout(
        title=dict(text=title, y=0.98),
        xaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        yaxis=dict(categoryorder="array", categoryarray=table[column].tolist()),
        barmode="overlay",
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=max(700, 32 * len(table) + 150),
        margin=dict(t=110, l=180),          # l = room on the left for the names of the bars
    )
    return fig


def chart_country_language(country_language):
    fig = go.Figure()
    for column, movies, name, color in [("country_rate", "country_movies", "Country of origin", RED),
                                        ("language_rate", "language_movies", "Original language", PINK)]:
        fig.add_trace(go.Bar(
            x=country_language["pair"],
            y=country_language[column],
            name=name,                                # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in country_language[column]],
            textposition="outside",
            customdata=country_language[movies],
            hovertemplate="<b>%{x}</b><br>" + name + ": %{y:.0f}% pass<br>%{customdata} movies<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text="Each country next to its language", y=0.98),
        barmode="group",                              # the 2 bars side by side
        xaxis=dict(title="", tickangle=-30),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=500,
        margin=dict(t=110, b=120, l=90),
    )
    return fig



def chart_location(location):
    fig = go.Figure()
    for place, color in [("Shot in the US", RED), ("Shot elsewhere", PINK)]:
        part = location[location["place"] == place]
        fig.add_trace(go.Bar(
            x=part["group"],
            y=part["rate"],
            name=place,                               # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in part["rate"]],
            textposition="outside",
            customdata=part["movies"],
            hovertemplate="<b>%{x}</b><br>" + place + ": %{y:.0f}% pass<br>%{customdata} movies<extra></extra>",
        ))

    fig.update_layout(
        title=dict(text="Movies shot in the United States or elsewhere", y=0.98),
        barmode="group",
        xaxis=dict(title=""),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110),
    )
    return fig


def chart_money(table, title, xtitle):
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=table["range"].astype(str),
        y=table["rate"],
        name="Movies of this range",                  # text in the legend
        marker_color=RED,
        text=[f"{rate:.0f}%" for rate in table["rate"]],
        textposition="outside",
        customdata=table["movies"],
        hovertemplate="<b>%{x}</b><br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
    ))
    fig.add_hline(y=AVERAGE, line_dash="dash", line_color=GREY)
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name=f"All movies: {AVERAGE:.0f}%",
                             line=dict(color=GREY, dash="dash")))

    fig.update_layout(
        title=dict(text=title, y=0.98),
        xaxis=dict(title=xtitle),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110),
    )
    return fig

# Used for 5.1 (directors and writers).
# Two groups of bars (directors, writers). Red = at least one woman, pink = only men.
def chart_crew(crew_rates):
    fig = go.Figure()
    for who, color in [("At least one woman", RED), ("Only men", PINK)]:
        part = crew_rates[crew_rates["who"] == who]
        fig.add_trace(go.Bar(
            x=part["job"],
            y=part["rate"],
            name=who,                                 # text in the legend
            marker_color=color,
            text=[f"{rate:.0f}%" for rate in part["rate"]],
            textposition="outside",
            customdata=part["movies"],
            hovertemplate="<b>%{x}</b>: " + who + "<br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))
    fig.add_hline(y=AVERAGE, line_dash="dash", line_color=GREY)
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name=f"All movies: {AVERAGE:.0f}%",
                             line=dict(color=GREY, dash="dash")))

    fig.update_layout(
        title=dict(text="Movies made by women or by men only", y=0.98),
        barmode="group",
        xaxis=dict(title=""),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110),
    )
    return fig


# One line per group, for each decade. "colors" = {group: color}.
def chart_decade_lines(table, colors, title):
    fig = go.Figure()
    for group, color in colors.items():
        part = table[table["group"] == group]
        fig.add_trace(go.Scatter(
            x=part["decade"],
            y=part["rate"],
            mode="lines+markers",
            name=group,                               # text in the legend
            line=dict(color=color, width=3),
            marker=dict(color=color, size=8),
            customdata=part["movies"],
            hovertemplate="<b>" + group + ", %{x}s</b><br>%{y:.0f}% pass the test<br>%{customdata} movies<extra></extra>",
        ))

    decades = sorted(table["decade"].unique())
    fig.update_layout(
        title=dict(text=title, y=0.98),
        xaxis=dict(title="Decade", tickvals=decades, ticktext=[f"{d}s" for d in decades]),
        yaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8"),
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        hovermode="x unified",
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=450,
        margin=dict(t=110),
    )
    return fig


CREW_COLORS = {"Directed by a woman": RED, "Directed by men only": PINK}


def directors_frame(table, group_name):
    """The data of the chart for one group (men or women): 5 traces, always in the same order."""
    # From the bottom to the top: by pass rate, then by number of movies.
    # So when 2 directors have the same rate, the one with the most movies is higher.
    table = table.sort_values(["rate", "movies"])
    places = list(range(1, len(table) + 1))
    group_average = table["group_average"].iloc[0]
    colors = [RED if side == "best" else PINK for side in table["side"]]
    return [
        # 0. Light bars up to 100%, with the hover box
        go.Bar(x=[100] * len(table), y=places, orientation="h", marker_color=LIGHT,
               customdata=table[["name", "rate", "movies"]],
               hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]:.0f}% pass the test"
                             "<br>%{customdata[2]} movies<extra></extra>",
               showlegend=False),
        # 1. The pass rate of each director
        go.Bar(x=table["rate"], y=places, orientation="h", marker_color=colors,
               text=[f"{rate:.0f}%" for rate in table["rate"]], textposition="outside",
               cliponaxis=False, hoverinfo="skip", showlegend=False),
        # 2. The names, written at x = 0 towards the left, so in the left margin (fixed width).
        # The spaces after each name leave a small gap before the bar.
        go.Scatter(x=[0] * len(table), y=places, mode="text", text=[f"{name}   " for name in table["name"]],
                   textposition="middle left", cliponaxis=False, hoverinfo="skip", showlegend=False),
        # 3. The average of the group (black dotted line), with its value on top
        go.Scatter(x=[group_average, group_average], y=[0.5, len(table) + 0.5], mode="lines+text",
                   text=["", f"{group_name}: {group_average:.0f}%"], textposition="top center",
                   line=dict(color=TEXT, dash="dot", width=2), name="Average of the group",
                   cliponaxis=False, hoverinfo="skip"),
        # 4. The average of all movies (grey dashed line)
        go.Scatter(x=[AVERAGE, AVERAGE], y=[0.5, len(table) + 0.5], mode="lines",
                   line=dict(color=GREY, dash="dash"), name=f"All movies: {AVERAGE:.0f}%",
                   hoverinfo="skip"),
    ]


def chart_directors(men_ranking, women_ranking):
    groups = {"Men directors": directors_frame(men_ranking, "All men directors"),
              "Women directors": directors_frame(women_ranking, "All women directors")}
    rows = max(len(men_ranking), len(women_ranking))

    # The chart starts with the men; each button plays the animation to its group
    fig = go.Figure(data=groups["Men directors"],
                    frames=[go.Frame(name=name, data=data) for name, data in reversed(groups.items())])
    # Squares of color in the legend (the bars have no legend of their own)
    for name, color in [("The 10 whose movies pass the most", RED), ("The 10 whose movies pass the least", PINK)]:
        fig.add_trace(go.Scatter(x=[None], y=[None], mode="markers", name=name,
                                 marker=dict(size=12, symbol="square", color=color)))

    animation = {"frame": {"duration": 900, "redraw": False},
                 "transition": {"duration": 900, "easing": "cubic-in-out"},
                 "mode": "immediate"}
    fig.update_layout(
        title=dict(text="Directors with 5 movies or more: how often their movies pass the test", y=0.98),
        updatemenus=[dict(
            type="buttons",
            direction="right",
            x=0, y=1.19, xanchor="left", yanchor="bottom",
            showactive=True,
            bgcolor="white",
            bordercolor=GREY,
            font=dict(family="Courier New", color=TEXT),
            buttons=[dict(label=name, method="animate", args=[[name], animation]) for name in groups],
        )],
        xaxis=dict(title="Movies passing the test", range=[0, 100], ticksuffix="%", gridcolor="#E6E0D8",
                   zeroline=False),
        yaxis=dict(range=[0.5, rows + 1.2], visible=False),
        barmode="overlay",
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom"),
        height=max(450, 32 * rows + 220),
        margin=dict(t=200, l=210, r=60),     # l = room for the names (always 210 pixels), r = room for "100%"
    )
    return fig



from PIL import Image


# The 2 images made in the notebook, side by side in a Plotly chart, with a title above each one.
from PIL import Image


def chart_word_cloud(word_hover, folder="images"):
    """word_hover = the middle of each word (for the hover).
    folder = where the 2 images are (in the page: "images", in the notebook: "../../bechdel-front/images")."""
    fig = go.Figure()
    # Invisible points in the middle of each word: hover near a word to see its numbers
    fig.add_trace(go.Scatter(
        x=word_hover["x"],
        y=word_hover["y"],
        mode="markers",
        marker=dict(size=20, opacity=0),
        customdata=word_hover[["keyword", "rate", "movies"]],
        hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]:.0f}% pass the test"
                      "<br>%{customdata[2]} movies<extra></extra>",
        showlegend=False,
    ))
    for x, file, title, color in [(0, "wordcloud_pass.png", "Keywords of movies that pass the test most", RED),
                                  (1.05, "wordcloud_fail.png", "Keywords of movies that fail the test most", TEXT)]:
        fig.add_layout_image(source=Image.open(f"{folder}/{file}"), x=x, y=1, sizex=1, sizey=2 / 3,
                             xref="x", yref="y", xanchor="left", yanchor="top", layer="below")
        fig.add_annotation(text=f"<b>{title}</b>", x=x + 0.5, y=1.02, xref="x", yref="y", yanchor="bottom",
                           showarrow=False, font=dict(size=14, color=color, family="Courier New"))
    fig.update_layout(
        title=dict(text="Keywords: the bigger the word, the further from the average", y=0.98),
        xaxis=dict(range=[0, 2.05], visible=False, fixedrange=True),
        yaxis=dict(range=[0.32, 1.08], visible=False, scaleanchor="x", fixedrange=True),   # scaleanchor: the images keep their shape
        plot_bgcolor=PAPER,
        paper_bgcolor=PAPER,
        font=dict(family="Courier New", color=TEXT),
        hoverlabel=dict(bgcolor="white", font_family="Courier New"),
        hoverdistance=40,                      # the hover box appears when the mouse is near a word
        height=450,
        margin=dict(t=50, l=10, r=10, b=10),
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

@st.cache_data
def load_genres():
    """Pass rate and number of movies of each genre (made in the notebook)."""
    return pd.read_json("data/genres.json")


genres = load_genres()
AVERAGE = 57.5      # share of all the movies of the dataset passing the test (%)

@st.cache_data
def load_stops(file):
    """Where the movies of a few genres stop in the test (made in the notebook)."""
    return pd.read_json(f"data/{file}")


stops_action_crime = load_stops("stops_action_crime.json")

stops_romcom_drama = load_stops("stops_romcom_drama.json")


@st.cache_data
def load_romcom_decades():
    """Pass rate of romantic comedies and of all movies, for each decade (made in the notebook)."""
    return pd.read_json("data/romcom_decades.json")


romcom_decades = load_romcom_decades()

stops_horror_scifi = load_stops("stops_horror_scifi.json")

stops_westerns_sport = load_stops("stops_westerns_sport.json")

stops_documentaries = load_stops("stops_documentaries.json")

@st.cache_data
def load_genre_decades():
    """Pass rate of horror, sci-fi, fantasy and all movies, for each decade (made in the notebook)."""
    return pd.read_json("data/horror_scifi_decades.json")


genre_decades = load_genre_decades()

@st.cache_data
def load_disney():
    """Disney animated movies: title, year, score and result (made in the notebook)."""
    return pd.read_json("data/disney.json")


disney = load_disney()

@st.cache_data
def load_doc_compare():
    """Pass rate of documentaries and all movies, with or without 2 named women (made in the notebook)."""
    return pd.read_json("data/documentaries.json")


doc_compare = load_doc_compare()

@st.cache_data
def load_table(file):
    """A small table made in the notebook (theme Country)."""
    return pd.read_json(f"data/{file}")


countries = load_table("countries.json")
country_language = load_table("country_language.json")
location = load_table("location.json")
studios = load_table("studios.json")
budget_rates = load_table("budget.json")
box_office = load_table("box_office.json")
ratings = load_table("ratings.json")
imdb_votes = load_table("votes.json")
mpa = load_table("mpa.json")
crew_rates = load_table("crew.json")
crew_decades = load_table("crew_decades.json")
cast_women = load_table("cast_women.json")
actors = load_table("actors.json")
synopsis_rates = load_table("synopsis.json")
top_keywords = load_table("keywords.json")
adaptations = load_table("adaptations.json")
duration = load_table("duration.json")
men_ranking = load_table("men_directors.json")
women_ranking = load_table("women_directors.json")
word_hover = load_table("word_hover.json")


# -------------------- EVIDENCE --------------------
@st.cache_resource(show_spinner=False)
def build_evidence():
    """All the charts of the page, made only once (not at every click)."""
    evidence = {
        "Pass rate over the years": (
            "Supported, although progress has been gradual. "
            "From the 1930s to the 1970s, the pass rate remained between 45% and 50%. "
            "It began to rise in the 1980s, reaching 52% in the 1980s, followed by 59% in the 2000s "
            "and 68% in the 2020s.",
            [chart_pass_rate(per_year)],
        ),
        "Big events (WWII, Hays Code, Netflix, #MeToo)": (
            "Partially supported. A peak occurred at the end of World War II: "
            "71% of films released in 1945 pass the test, compared with only 41% in 1946. "
            "The end of the Hays Code in 1968 did not coincide with an increase in the pass rate "
            "(48% during its enforcement, compared with 45% between 1968 and 1980). "
            "Following the #MeToo movement, the pass rate rose from 62% (2010–2016) "
            "to 68% (2018–2026), although it was already trending upwards. "
            "With only 58 Netflix films in our dataset, the sample is too small to draw meaningful conclusions.",
            [chart_big_events(per_year)],
        ),
        "Remakes vs originals": (
            "Not really. In 56 of the 77 pairs, the remake keeps the result of its original. "
            "12 remakes pass when the original failed, but 9 do the opposite: "
            "in the end, 66% of the remakes pass, against 62% of the originals.",
            [chart_remakes(pairs)],
        ),
        "History, war, biopics": (
            "Supported. The three genres have pass rates below the overall average (58%). "
            "54% for biopics, 48% for historic films and 37% for war films. "
            "War epics are among the worst of all genres: only 16% of them pass.",
            [chart_genres(genres, ["History", "War", "War Epic", "Biography"], AVERAGE)],
        ),
        "Action, adventure, thriller, crime": (
            "Supported, although the gap is smaller than expected. "
            "All four genres have pass rates below the overall average (58%): "
            "45% for action, 46% for crime, 50% for adventure and 52% for thrillers. "
            "However, 55% of action films fail the test, rather than the anticipated 70–80%. "
            "Crime films often feature two named women, but 31% fail to meet the second criterion: "
            "a conversation between them, compared with 21% of films overall.",
            [chart_genres(genres, ["Action", "Adventure", "Thriller", "Crime"], AVERAGE),
             chart_stops(stops_action_crime)],
        ),
        "Romcoms and drama": (
            "Mostly rejected. Contrary to our expectations, romantic comedies have "
            "above-average pass rates in every decade, with 62% before 2000 "
            "and 74% since 2000. "
            "However, the third criterion proves particularly challenging, as expected: "
            "17% of romantic comedies released before 2000 fail because their female characters "
            "only talk about men, compared with 10% of films overall. "
            "The pass rate for dramas (59%) is close to the overall average (58%), "
            "rather than the expected 65%.",
            [chart_romcom_decades(romcom_decades), chart_stops(stops_romcom_drama)],
        ),
        "Horror, sci-fi, fantasy": (
            "Rejected. Contrary to our expectations, horror has one of the highest pass rates "
            "across all genres (67%, compared with 58% overall). "
            "Female characters are also more likely to interact with each other: "
            "only 16% of horror films fail to meet the second criterion, compared with 21% of films overall. "
            "Pass rates for sci-fi and fantasy films have increased considerably since 2000 "
            "(from 38% to 57% for sci-fi and from 46% to 64% for fantasy). "
            "However, sci-fi remains slightly below the overall average, while fantasy now exceeds it.",
            [chart_stops(stops_horror_scifi), chart_genre_decades(genre_decades)],
        ),
        "Animation and Disney": (
            "Rejected. Animated films have a pass rate of 59%, close to the overall average (58%), "
            "as do the 74 Disney animated films in our dataset (58%). "
            "Contrary to our expectations, classic Disney princess films pass the test: "
            "Snow White, Cinderella, Sleeping Beauty, The Little Mermaid, "
            "Beauty and the Beast, Pocahontas and Mulan. "
            "Films that fail tend to revolve around male protagonists or animal characters, "
            "such as Pinocchio, Bambi, The Jungle Book, The Lion King and Aladdin. "
            "Of the 23 Disney films released since 2008 in our dataset, 21 pass the test.",
            [chart_genres(genres, ["Animation", "Hand-Drawn Animation", "Computer Animation"], AVERAGE),
             chart_disney(disney)],
        ),
        "Westerns and sports": (
            "Supported. Westerns have the lowest pass rate among the main genres "
            "(25%, compared with 58% overall). "
            "Sports films and war films also have particularly low pass rates (37%). "
            "Spaghetti westerns perform even more poorly, with only one of the 21 films "
            "in our dataset passing the test. "
            "These genres tend to feature predominantly male characters: "
            "22% of westerns and 48% of spaghetti westerns fail to meet the first criterion "
            "(featuring at least two named women), compared with 11% of films overall.",
            [chart_genres(genres, ["Western", "Sport"], AVERAGE), chart_stops(stops_westerns_sport)],
        ),
        "Documentaries": (
            "Supported. Documentaries have a lower pass rate than the overall average "
            "(41%, compared with 58%). "
            "This can largely be explained by the fact that 43% fail to meet the first criterion, "
            "compared with 11% of films overall. "
            "Documentaries often rely on direct-to-camera interviews, "
            "and the people featured are not always named. "
            "Among films that meet the first criterion, documentaries have a higher pass rate "
            "than other films (72%, compared with 64%). "
            "Docudramas, which incorporate dramatized scenes, almost always meet "
            "the first criterion (93%).",
            [chart_stops(stops_documentaries), chart_doc_compare(doc_compare)],
        ),
        "Countries and languages": (
            "Supported. Our data is mostly American: 57% of the movies come from the United States "
            "(73% if we count co-productions), and 77% are in English. "
            "A country and its language do follow the same trend: France 52% and French 54%, "
            "Italy 46% and Italian 43%, Japan 61% and Japanese 61%. "
            "Hong Kong, Italian, Chinese and French movies pass the least; Australian, Irish and Canadian movies pass the most.",
            [chart_ranking(countries, "country", ["United States"],
                           "Share of movies passing the test, by country (at least 50 movies)", "United States"),
             chart_country_language(country_language)],
        ),
        "Filming location": (
            "Supported. The filming location changes nothing: 57% of the movies shot in the United States pass, "
            "against 56% of the movies shot elsewhere. It's the same for American movies only (57% and 56%).",
            [chart_location(location)],
        ),
        "Production companies": (
            "Supported. Big studios pass less: 53% of their movies pass, against 60% for the other companies, "
            "and 61% for the small companies (3 movies or less in our data). "
            "Warner, MGM and Columbia are the lowest (about 50%); Disney is the only big studio above the average (60%). "
            "Small companies are well represented: 66% of the 15,105 companies made only one movie of our data.",
            [chart_ranking(studios, "studio", ["All big studios", "All other companies", "Small companies only"],
                           "Big studios and smaller companies",
                           "Groups of companies", "Each big studio")],
        ),
        "Budget and box office": (
            "Supported, especially for the box office. Compared with the movies of the same year, the bigger the "
            "success, the less the movie passes: 61% for the bottom 25%, 51% for the top 10%. "
            "For the budget it is less clear: the movies from $50M to $100M pass the least (46%), "
            "but the biggest budgets (over $100M) are back to 54%.",
            [chart_money(budget_rates, "Pass rate by budget", "Budget of the movie"),
             chart_money(box_office, "Pass rate by box office, compared with the movies of the same year",
                         "Box office rank in its year")],
        ),
        "Ratings": (
            "Supported. The better the IMDb rating, the less the movie passes: 66% of the movies rated under 5 "
            "pass, against 54% of those rated 7 to 8, and only 46% of those rated 8 or more. "
            "The link is steady but weak (correlation of -0.08): the rating alone doesn't decide the test.",
            [chart_money(ratings, "Pass rate by IMDb rating", "IMDb rating (out of 10)")],
        ),
        "Popularity (number of votes)": (
            "Supported. The more votes, the less the movie passes: 62% of the movies with under 1,000 votes pass, "
            "against 52% from 100,000 votes, and 49% for the most famous ones (500,000 votes or more).",
            [chart_money(imdb_votes, "Pass rate by number of IMDb votes", "Number of IMDb votes")],
        ),
        "Age rating (MPA)": (
            "Rejected. R-rated movies (under 17 with an adult) pass just like the average: 57%, against 58%. "
            "The 32 NC-17 movies (18+) even pass the most (66%). "
            "PG-13 movies pass a bit more than the others (61%): there is no real link between the age rating and the test.",
            [chart_money(mpa, "Pass rate by age rating (MPA)", "Age rating, from all ages (G) to 18+ (NC-17)")],
        ),
        "Women directors and writers": (
            "Rejected. The first half is true: only 12% of our movies are directed by at least one woman "
            "(and 30% are written by at least one woman). But the pass rate is not the same at all: "
            "85% of the movies directed by a woman pass, against 54% of those directed by men only. "
            "Same thing for the writers: 77% against 50%. The gap is there in every decade since the 1980s.",
            [chart_crew(crew_rates),
             chart_decade_lines(crew_decades, CREW_COLORS, "Movies directed by women or by men only, by decade")],
        ),
        "Women in the cast": (
            "Supported, and it is the strongest link we found. With less than 10% of women in the top 10 actors, "
            "only 13% of the movies pass; with 50% of women or more, 89% pass. "
            "The pass rate goes up at every step (correlation of 0.47).",
            [chart_money(cast_women, "Pass rate by share of women in the cast", "Share of women among the top 10 actors")],
        ),
        "Actors and actresses": (
            "Supported, except for Isabelle Huppert. Among the 430 names with 15 movies or more (top 5 billed), "
            "the movies of actresses pass 73% of the time on average, against 47% for actors. "
            "Brad Pitt is on the failing side (30% of his 40 movies pass) and Kate Winslet on the passing side (79%). "
            "But Isabelle Huppert's movies pass a lot: 81% of her 21 movies.",
            [chart_ranking(actors, "name", ["Brad Pitt", "Kate Winslet", "Isabelle Huppert"],
                           "Actors and actresses (15 movies or more, top 5 billed)", "Our examples", "The most extreme")],
        ),
         "Directors": (
            "Supported. Among the 497 men directors with 5 movies or more, 23 always pass the test "
            "(James Cameron, Robert Altman, Yorgos Lanthimos…) and 23 never pass "
            "(Michael Mann, Sylvester Stallone, and pioneers of the 1890s like Louis Lumière). "
            "Women directors are rarer: only 27 have 5 movies or more, and none has 10. "
            "They are almost all on the passing side (84% on average): only Kathryn Bigelow is under the average (29%).",
            [chart_directors(men_ranking, women_ranking)],
        ),
        "Synopsis and keywords": (
            "Supported. 79% of the movies whose synopsis says “she” or “her” pass, against 45% of the others. "
            "When the synopsis only says “she” or “her” (and never “he” or “his”), 89% pass; "
            "when it only says “he” or “his”, 35% pass. The keywords tell the same story: "
            "“female friendship” passes 97% of the time, “male friendship” only 26%.",
                        [chart_money(synopsis_rates, "Pass rate by words used in the synopsis", "The synopsis contains…"),
             chart_ranking(top_keywords, "keyword", top_keywords.nlargest(8, "rate")["keyword"].tolist(),
                           "The keywords that pass the most and the least (80 movies or more)",
                           "Pass the most", "Pass the least"),
            chart_word_cloud(word_hover)],
        ),
        "Book adaptations": (
            "Rejected. The 1,221 movies with the keyword “based on novel or book” pass 54% of the time, "
            "a bit less than the average (58%). Other adaptations pass much more: "
            "young adult novels (80%), children's books (70%), plays and musicals (67%).",
            [chart_ranking(adaptations, "keyword", ["based on novel or book"], "Adaptations: based on…",
                           "Book adaptations", "Other adaptations")],
        ),
        "Duration": (
            "Rejected. A longer movie doesn't pass more: the movies from 80 to 110 minutes pass the most (60%), "
            "then the longer the movie, the less it passes (51% from 140 minutes). "
            "Only the very short movies (under 80 minutes, often old silent movies) pass less (48%). "
            "There is almost no link (correlation of 0.04).",
            [chart_money(duration, "Pass rate by duration", "Duration of the movie (minutes)")],
        ),
    }
    return evidence


EVIDENCE = build_evidence()

# -------------------- STYLE --------------------
MAROON = "#843449"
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
    color: #843449;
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
    color: #843449;
}

/* THE HYPOTHESIS, THE MOTIVE, THE INVESTIGATION, THE EVIDENCE */
.section-label {
    margin: 18px 0 -4px 0;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #843449;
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

/* Filet vertical des titres de dossiers */
.case-head > div {
    border-left: 3px solid #843449;
    padding-left: 16px;
}

.case-head {
    border-bottom: 1px solid #C9B48E;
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
st.image("images/phantom_lady.png", width="stretch")
st.caption("Phantom Lady (1944) by Robert Siodmak starring Ella Raines — Bechdel Test: Passed ✓")
st.space("medium")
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
