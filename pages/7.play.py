import json
import math
import random
from pathlib import Path

import streamlit as st

# -------------------- SETTINGS --------------------

BASE_DIR = Path(__file__).resolve().parent.parent
ROUNDS = 10  # number of films in one game

# What each score means (same wording as the home page)
SCORES = {
    0: ("Fail at step 1", "Fewer than two named women"),
    1: ("Fail at step 2", "They never talk to each other"),
    2: ("Fail at step 3", "They only talk about a man"),
    3: ("Pass", "They talk about something else"),
}
CRITERIA = ["Two named women", "They talk to each other", "About something other than a man"]


@st.cache_data(show_spinner=False)
def load_films():
    """480 famous rated films (120 for each score), made in the notebook."""
    with open(BASE_DIR / "data" / "quiz_films.json", encoding="utf-8") as f:
        return json.load(f)


films = load_films()

# -------------------- STYLE --------------------

st.markdown("""
<style>
/* Use the full width of the screen (same as the Fun facts page) */
.block-container, [data-testid="stMainBlockContainer"] {
    max-width: 96% !important;
}
/* Synopsis card: same vintage paper as the Criterion cards */
.st-key-quiz-card, .st-key-quiz-reveal, .st-key-quiz-end {
    background: radial-gradient(ellipse at center, #FAF5EA 20%, #F4EDDF 75%, #E3D4BC 100%) !important;
    border: 1px solid #D8C6A4 !important;
    border-radius: 4px !important;
    box-shadow: inset 0 0 15px rgba(139, 110, 70, 0.12);
    padding: 22px 26px !important;
}
.quiz-synopsis {
    font-size: 19px;
    line-height: 1.55;
    color: #171717;
}
/* The 4 answer buttons */
[class*="st-key-guess-"] button {
    background: #FAF5EA !important;
    border: 1px solid #843449 !important;
    color: #843449 !important;
    min-height: 74px;
}
[class*="st-key-guess-"] button:hover {
    background: #A3223D !important;
    color: #FFFFFF !important;
}
[class*="st-key-guess-"] button p {
    font-family: "Courier New", monospace !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}
/* Next / play again buttons */
.st-key-next-film button, .st-key-play-again button, .st-key-wi-random button {
    background: #A3223D !important;
    color: #FFFFFF !important;
    border: none !important;
}
.st-key-next-film button p, .st-key-play-again button p, .st-key-wi-random button p {
    font-family: "Courier New", monospace !important;
    font-weight: 700 !important;
}
/* Folder tabs (same as the Who's Who page) */
.st-key-gametabs {
    border-bottom: 4px solid #A3223D;
    gap: 0;
}
.st-key-gametabs [data-testid="stHorizontalBlock"] { gap: 8px; }
[class*="st-key-gametab-"] button {
    height: 58px;
    margin-bottom: -1px;
    border: 1px solid #C9B48E;
    border-bottom: none;
    border-radius: 10px 10px 0 0;
    background: linear-gradient(#FAF5EA, #F2E9D8);
    transition: background 0.2s;
}
[class*="st-key-gametab-"] button p {
    font-family: "Courier New", monospace !important;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #2B2523 !important;
}
[class*="st-key-gametab-"] button:hover { background: #FAF5EA; border-color: #A3223D; }
[class*="st-key-gametab-"] button:focus:not(:active) { border-color: #C9B48E; }
</style>
""", unsafe_allow_html=True)

# -------------------- GAME 1: GUESS THE SCORE --------------------


def new_game():
    st.session_state.quiz_films = random.sample(range(len(films)), ROUNDS)
    st.session_state.quiz_round = 0        # index of the current film
    st.session_state.quiz_guess = None     # the visitor's answer for this film
    st.session_state.quiz_history = []     # (film, guess) for every answered film


def answer(guess):
    st.session_state.quiz_guess = guess
    film = films[st.session_state.quiz_films[st.session_state.quiz_round]]
    st.session_state.quiz_history.append((film, guess))


def next_film():
    st.session_state.quiz_round += 1
    st.session_state.quiz_guess = None


def guess_the_score():
    """Game 1: read a synopsis, guess the Bechdel score."""
    if "quiz_films" not in st.session_state:
        new_game()

    game_over = st.session_state.quiz_round >= ROUNDS
    history = st.session_state.quiz_history
    points = sum(film["score"] == guess for film, guess in history)

    st.subheader("Guess the Score")
    st.write(
        "Read the synopsis of a real film and guess how many of the three Bechdel criteria it meets. "
        "Can you tell from the story alone?"
    )
    st.caption("CRITERIA: TWO NAMED WOMEN · THEY TALK TO EACH OTHER · ABOUT SOMETHING OTHER THAN A MAN")
    st.write("")

    # -------------------- END OF THE GAME --------------------

    if game_over:
        close = sum(abs(film["score"] - guess) == 1 for film, guess in history)
        if points >= 7:
            message = "Impressive! You read films like a Bechdel expert."
        elif points >= 4:
            message = "Not bad! The synopsis gives some clues, but not all of them."
        else:
            message = "Tricky, isn't it? A synopsis rarely tells you who talks to whom."

        with st.container(key="quiz-end"):
            st.caption("FINAL SCORE")
            st.markdown(f"## {points} / {ROUNDS}")
            st.write(f"{message} You were one step away {close} time(s).")

        rows = ""
        for film, guess in history:
            mark = "✓" if film["score"] == guess else "✗"
            rows += (
                f'<tr style="border-top:1px solid #D8C6A4;">'
                f'<td style="padding:6px 10px;"><i>{film["title"]}</i> ({film["year"]})</td>'
                f'<td style="padding:6px 10px; text-align:center;">{guess}</td>'
                f'<td style="padding:6px 10px; text-align:center; font-weight:700; color:#843449;">{film["score"]}</td>'
                f'<td style="padding:6px 10px; text-align:center;">{mark}</td></tr>'
            )
        st.markdown(
            f'''
<table style="width:100%; border-collapse:collapse; font-size:14px; margin-top:16px;">
<thead><tr><th style="text-align:left; padding:6px 10px;">Film</th>
<th style="padding:6px 10px;">Your guess</th><th style="padding:6px 10px;">Real score</th>
<th style="padding:6px 10px;">Right?</th></tr></thead>
<tbody>{rows}</tbody></table>
''',
            unsafe_allow_html=True,
        )
        st.write("")
        st.button("Play again", key="play-again", on_click=new_game, width="stretch")
        return

    # -------------------- THE SYNOPSIS --------------------

    round_number = st.session_state.quiz_round + 1
    film = films[st.session_state.quiz_films[st.session_state.quiz_round]]
    guess = st.session_state.quiz_guess

    st.progress(round_number / ROUNDS, text=f"Film {round_number} of {ROUNDS} · Score so far: {points}")

    with st.container(key="quiz-card"):
        details = " · ".join(str(x) for x in [film["genre"].upper(), film["year"]] if x)
        st.caption(f"MYSTERY FILM · {details}")
        # The longer plot when there is one (the short one is often the same sentence, shorter)
        st.markdown(f'<div class="quiz-synopsis">{film["plot"] or film["synopsis"]}</div>', unsafe_allow_html=True)

    st.write("")

    # -------------------- THE QUESTION --------------------

    if guess is None:
        st.subheader("How many criteria does it meet?")
        columns = st.columns(4)
        for score, column in enumerate(columns):
            label, meaning = SCORES[score]
            column.button(
                f"{score} / 3",
                key=f"guess-{score}",
                on_click=answer,
                args=(score,),
                width="stretch",
            )
            column.caption(f"{label.upper()} · {meaning.lower()}")
        return

    # -------------------- THE ANSWER --------------------

    real = film["score"]
    if guess == real:
        st.success(f"Spot on! It is a {real} / 3.", icon="🎬")
    elif abs(guess - real) == 1:
        st.warning(f"So close! You said {guess}, it is a {real} / 3.", icon="🎞️")
    else:
        st.error(f"Not quite. You said {guess}, it is a {real} / 3.", icon="🎞️")

    with st.container(key="quiz-reveal"):
        col_poster, col_text = st.columns([1, 2], gap="medium")
        with col_poster:
            if film["poster"]:
                st.image(film["poster"], width="stretch")
        with col_text:
            st.caption("THE FILM WAS")
            st.markdown(f"### *{film['title']}*")
            st.write(f"{film['year']}" + (f" · directed by {film['director']}" if film["director"] else ""))
            label, meaning = SCORES[real]
            st.markdown(f"**{label}** · {meaning.lower()}.")
            checks = ""
            for number, criterion in enumerate(CRITERIA, start=1):
                met = number <= real
                colour = "#2F6B4F" if met else "#A3223D"
                checks += (
                    f'<div style="font-size:15px; margin:4px 0;">'
                    f'<span style="color:{colour}; font-weight:700;">{"✓" if met else "✗"}</span> '
                    f'{criterion}</div>'
                )
            st.markdown(checks, unsafe_allow_html=True)

    st.write("")
    last = round_number == ROUNDS
    st.button("See my results" if last else "Next film", key="next-film", on_click=next_film, width="stretch")
    st.caption("Bechdel scores from bechdeltest.com.")


# -------------------- GAME 2: WHAT IF? --------------------
# Same data as the Who's Who page (data/actor_profiles.json): same people, same numbers.
# Each choice nudges the chance up or down, from the pass rate of the real films with that choice.
# Small groups are pulled toward the average (SHRINK fake average films), and the nudges are
# softened (DAMP) because the choices overlap (a director often works in the same decade and genre).
WI_PEOPLE = {  # menu name -> job in actor_profiles.json
    "Actor or actress": "actor",
    "Director": "director",
    "Screenwriter": "writer",
    "Producer": "producer",
    "Studio": "studio",
}
WI_FEATURES = ["Decade", "Genre"] + list(WI_PEOPLE)
SHRINK, DAMP = 10, 0.7
GREEN, RED = "#326448", "#A3223D"


@st.cache_resource(show_spinner=False)  # read once for everyone (big file), no loading message
def load_what_if():
    """Everything the game needs, read once from the Who's Who data."""
    with open(BASE_DIR / "data" / "actor_profiles.json", encoding="utf-8") as f:
        data = json.load(f)
    movies = data["movies"]

    # Rates: menu -> choice -> [passes, films]
    rates = {"Decade": {}, "Genre": {}}
    for movie in movies.values():
        decade = f"{movie['year'] // 10 * 10}s"
        for feature, values in (("Decade", [decade]), ("Genre", movie["genres"])):
            for value in values:
                count = rates[feature].setdefault(value, [0, 0])
                count[0] += movie["score"] == 3
                count[1] += 1
    rates["Decade"] = dict(sorted(rates["Decade"].items()))
    rates["Genre"] = dict(sorted(rates["Genre"].items()))

    # People and studios: same lists as Who's Who, sorted by name
    film_people = {}  # imdb -> menu -> [(order, name)]
    for feature, job in WI_PEOPLE.items():
        rates[feature] = {}
        for person in sorted((p for p in data["profiles"] if p.get("job", "actor") == job),
                             key=lambda p: p["name"]):
            name = person["name"]
            if name in rates[feature]:  # two people with the same name
                name = f"{name} ({person['first_year']})"
            rates[feature][name] = [round(person["pass_rate"] * person["movies"] / 100), person["movies"]]
            for imdb, order in person["films"]:
                film_people.setdefault(imdb, {}).setdefault(feature, []).append((order, name))

    # For each film: its values for every menu (first-billed actor first)
    films = []
    for imdb, movie in movies.items():
        people = film_people.get(imdb, {})
        film = {
            "title": movie["title"], "year": movie["year"], "votes": movie["votes"] or 0,
            "score": movie["score"],
            "Decade": [f"{movie['year'] // 10 * 10}s"],
            "Genre": movie["genres"],
        }
        for feature in WI_PEOPLE:
            film[feature] = [name for _, name in sorted(people.get(feature, []))]
        films.append(film)

    passes = sum(m["score"] == 3 for m in movies.values())
    order = sorted(range(len(films)), key=lambda i: -films[i]["votes"])
    labels = [f"{film['title']} ({film['year']})" for film in films]
    return {"base": [passes, len(movies)], "rates": rates, "films": films, "order": order, "labels": labels}


def logit(p):
    return math.log(p / (1 - p))


def smoothed_rate(passes, n, base):
    return (passes + SHRINK * base) / (n + SHRINK)


def fill_from_film(film):
    """Copy the decade, genre, director... of a real film into the choices."""
    for feature in WI_FEATURES:
        st.session_state[f"wi-{feature}"] = film[feature][0] if film[feature] else "Any"


def pick_film(data):
    """A film was chosen in the list: copy its choices."""
    number = st.session_state["wi-pick"]
    if number is not None:
        fill_from_film(data["films"][number])


def random_film(data):
    """A real famous film (one of the 1,000 most voted), chosen at random."""
    number = random.choice(data["order"][:1000])
    st.session_state["wi-pick"] = number
    fill_from_film(data["films"][number])


def reset_choices():
    """Start from scratch: every choice back to Any."""
    for feature in WI_FEATURES:
        st.session_state[f"wi-{feature}"] = "Any"
    st.session_state["wi-pick"] = None


def what_if():
    """Game 2: build a film and see its chance of passing the test."""
    data = load_what_if()
    passes, total = data["base"]
    base = passes / total

    st.subheader("What If?")
    st.write(
        "Build your own film: pick a decade, a genre, an actress, a director... and see its chance "
        "of passing the test. Then change one choice and watch the chance move."
    )
    st.caption("BASED ON THE PASS RATE OF THE REAL FILMS THAT SHARE EACH CHOICE")

    # Three ways to start: a film from the list, a random famous film, or from scratch
    col_pick, col_random, col_reset = st.columns([2, 1, 1], vertical_alignment="bottom")
    col_pick.selectbox(
        "Start from a real film",
        data["order"],
        index=None,
        format_func=data["labels"].__getitem__,
        placeholder="Type a title...",
        key="wi-pick",
        on_change=pick_film,
        args=(data,),
    )
    col_random.button("🎲 Random famous film", key="wi-random", on_click=random_film,
                      args=(data,), width="stretch")
    col_reset.button("Start from scratch", key="wi-reset", on_click=reset_choices, width="stretch")

    # Only this part reloads when a choice changes: the long film list above stays as it is (faster)
    what_if_board(data, base)


@st.fragment
def what_if_board(data, base):
    """The choices, the chance and the real films (reloads alone, like a mini page)."""
    st.write("")
    left, right = st.columns([1, 1], gap="large")

    # The choices
    with left:
        choices = {}
        for feature in WI_FEATURES:
            options = ["Any"] + list(data["rates"][feature])
            choices[feature] = st.selectbox(feature, options, key=f"wi-{feature}")

    # The estimate, choice by choice
    chosen = {f: v for f, v in choices.items() if v != "Any"}
    z = logit(base)
    steps = []
    for feature, value in chosen.items():
        p, n = data["rates"][feature][value]
        z += DAMP * (logit(smoothed_rate(p, n, base)) - logit(base))
        steps.append((feature, value, p / n, n, 1 / (1 + math.exp(-z))))
    chance = 1 / (1 + math.exp(-z))
    colour = GREEN if chance >= base else RED

    with right:
        with st.container(key="quiz-reveal"):
            st.caption("CHANCE TO PASS THE TEST")
            st.markdown(
                f"""
<div style="font-family:'Courier New', monospace; font-weight:700; font-size:56px; color:{colour}; line-height:1.1;">
{chance:.0%}</div>
<div style="position:relative; height:12px; background:#F2E5E8; border-radius:6px; margin:14px 0 6px 0;">
  <div style="width:{chance * 100:.1f}%; height:12px; background:{colour}; border-radius:6px;"></div>
  <div style="position:absolute; left:{base * 100:.1f}%; top:-5px; width:2px; height:22px; background:#2B2523;"></div>
</div>
<div style="font-size:13px; color:#555555;">Black mark = average of all films ({base:.1%})</div>
""",
                unsafe_allow_html=True,
            )
            if not chosen:
                st.write("Pick at least one choice on the left to change the chance.")
            for feature, value, rate, n, _ in steps:
                up = rate >= base
                arrow = f'<span style="color:{GREEN if up else RED}; font-weight:700;">{"▲" if up else "▼"}</span>'
                st.markdown(
                    f'<div style="font-size:15px; margin:6px 0;">{arrow} <b>{value}</b> '
                    f'<span style="color:#555555;">({feature.lower()})</span>: {rate:.0%} of '
                    f'{n:,} films pass</div>',
                    unsafe_allow_html=True,
                )

    # Real films closest to the choices: the most choices in common first, then the most famous
    if chosen:
        def in_common(film):
            return sum(value in film[feature] for feature, value in chosen.items())

        exact = [film for film in data["films"] if in_common(film) == len(chosen)]
        st.write("")
        st.markdown("#### Real films like this")
        if exact:
            real_rate = sum(f["score"] == 3 for f in exact) / len(exact)
            st.write(f"{len(exact):,} real film(s) match all your choices, and {real_rate:.0%} of them pass.")
        else:
            st.write("No real film matches all your choices: this film has never been made! "
                     "Here are the closest ones.")
        closest = sorted(data["films"], key=lambda f: (-in_common(f), -f["votes"]))[:8]
        rows = ""
        for film in closest:
            label, meaning = SCORES[film["score"]]
            rows += (
                f'<tr style="border-top:1px solid #D8C6A4;">'
                f'<td style="padding:6px 10px;"><i>{film["title"]}</i> ({film["year"]})</td>'
                f'<td style="padding:6px 10px; text-align:center;">{in_common(film)} of {len(chosen)}</td>'
                f'<td style="padding:6px 10px; text-align:center; font-weight:700; color:#843449;">{film["score"]} / 3</td>'
                f'<td style="padding:6px 10px;">{label}</td></tr>'
            )
        st.markdown(
            f"""
<table style="width:100%; border-collapse:collapse; font-size:14px;">
<thead><tr><th style="text-align:left; padding:6px 10px;">Film</th>
<th style="padding:6px 10px;">Choices in common</th>
<th style="padding:6px 10px;">Score</th><th style="text-align:left; padding:6px 10px;">Result</th></tr></thead>
<tbody>{rows}</tbody></table>
""",
            unsafe_allow_html=True,
        )

    st.caption(
        "An estimate, not a prediction: right about pass or fail about 2 times out of 3 on our films. "
        "Same people as the Who's Who page: actors and actresses with 15+ rated films, directors, "
        "screenwriters and producers with 5+, studios with 10+."
    )


# -------------------- PAGE: TITLE + GAME TABS --------------------
# To add a game later: write a function like guess_the_score() and add it here
GAMES = {
    "Guess the Score": guess_the_score,
    "What If?": what_if,
}

st.caption("GAMES / YOUR TURN")
st.title("Your Turn to Play")
st.write("Put your Bechdel instinct to the test with real films from our data.")

# Folder tabs: clicking a tab opens its game
names = list(GAMES)
st.session_state.setdefault("game_tab", 0)
with st.container(key="gametabs"):
    columns = st.columns(len(names))  # the tabs share the whole width
    for k, (column, name) in enumerate(zip(columns, names)):
        if column.button(name, key=f"gametab-{k}", width="stretch"):
            st.session_state["game_tab"] = k
            st.rerun()
open_tab = min(st.session_state["game_tab"], len(names) - 1)
st.markdown(
    f"<style>.st-key-gametab-{open_tab} button {{ background: #A3223D; border-color: #A3223D; }}"
    f".st-key-gametab-{open_tab} button:hover {{ background: #A3223D; }}"
    f".st-key-gametab-{open_tab} button p {{ color: #FFFFFF !important; }}</style>",
    unsafe_allow_html=True,
)
st.write("")

GAMES[names[open_tab]]()
