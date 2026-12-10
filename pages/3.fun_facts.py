import streamlit as st

# -------------------- STYLE --------------------
# Inspired by "Steel" by Steffen Knoeller (CSS Zen Garden #219, CC BY-NC-SA):

STYLE = """
<style>

/* use the whole width of the screen on this page */
.block-container, [data-testid="stMainBlockContainer"] {
    max-width: 96% !important;
    padding-top: 2.5rem !important;
    padding-bottom: 0 !important;
}

.stage {
    position: relative;
    height: calc(100vh - 240px);
    min-height: 520px;
    overflow: hidden;
    background: radial-gradient(ellipse at 50% 0%, #3a3a3a 0%, #111 55%, #000 100%);
    perspective: 1400px;
    font-family: 'Avenir Next', Avenir, sans-serif;
}

/* the radio buttons are invisible but still usable with the keyboard */
.fact-radio {
    position: absolute;
    top: 0;
    left: 0;
    opacity: 0;
    pointer-events: none;
}

/* clicking the empty background puts the card back */
.backdrop {
    position: absolute;
    inset: 0;
    z-index: 0;
    cursor: default;
}

/* clapperboard stripes at the top */
.clapper {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 42px;
    z-index: 50;
    background: repeating-linear-gradient(-55deg, #f2f2f2 0 34px, #0a0a0a 34px 68px);
    border-bottom: 6px solid #0a0a0a;
}

/* a visible card hangs somewhere on the stage, drops in on load */
.hanger, .rig {
    position: absolute;
    display: block;
    width: clamp(150px, 12vw, 220px);
    cursor: pointer;
    animation: drop 1.4s cubic-bezier(.3, 1.4, .5, 1) backwards;
    transition: left 0.7s ease-in-out, top 0.7s ease-in-out, transform 0.7s ease-in-out,
        opacity 0.5s ease-out, filter 0.5s ease-out;
}
@keyframes drop {
    from { transform: translateY(-120vh); }
    to   { transform: translateY(0); }
}

/* the card swings inside its hanger */
.panel {
    position: relative;
    transform-origin: 50% -300px;
    animation: sway 6s ease-in-out infinite alternate;
}
.hanger:hover .panel { animation-play-state: paused; }
@keyframes sway {
    from { transform: rotate(var(--tilt-a)) rotateY(var(--turn-a)); }
    to   { transform: rotate(var(--tilt-b)) rotateY(var(--turn-b)); }
}

/* the cables live on their own layer, behind every card ("rig"):
   an invisible copy of each card that moves exactly like it, with only the cables drawn */
.rig { z-index: 1; pointer-events: none; }
.rig .panel { height: 0; }
.rig .panel::before,
.rig .panel::after {
    content: "";
    position: absolute;
    bottom: 100%;
    width: 2px;
    height: 2000px;
    background: #777;
}
.rig .panel::before { left: 14%; }
.rig .panel::after { right: 14%; }

.face {
    padding: 12px 14px 14px 14px;
    background: #050505;
    border: 2px solid #ddd;
    color: #fff;
}

/* mouse over a card: it lights up */
.hanger:hover .face { border-color: #fff; box-shadow: 0 0 25px rgba(255, 255, 255, 0.25); }
.hanger:hover .text { color: #fff; }

/* a card is chosen: all the others fade away */
.stage:has(.fact-radio:not(.none):checked) .hanger,
.stage:has(.fact-radio:not(.none):checked) .rig {
    opacity: 0.07;
    filter: blur(3px);
}
.stage:has(.fact-radio:not(.none):checked) .backdrop { cursor: zoom-out; }

/* the chosen card goes to the center: those rules are written in Python (chosen_css) */

/* keyboard users see where they are */
.stage:has(.fact-radio:focus-visible) .face { outline-color: #f2c14e; }

/* arrows and close button, only shown when a card is chosen */
.arrow, .close {
    position: absolute;
    z-index: 90;
    display: none;
    align-items: center;
    justify-content: center;
    background: #f2f2f2;
    color: #000;
    font-weight: 900;
    cursor: pointer;
    user-select: none;
}
.arrow {
    top: 52%;
    width: 54px;
    height: 54px;
    margin-top: -27px;
    font-size: 2rem;
    border-radius: 50%;
}
.arrow:hover, .close:hover { background: #fff; transform: scale(1.1); }
.arrow.prev { left: 4%; }
.arrow.next { right: 4%; }
.close {
    top: 60px;
    right: 3%;
    padding: 4px 12px;
    font-size: 0.8rem;
    text-transform: uppercase;
}
.stage:has(.fact-radio:not(.none):checked) .close { display: flex; }

/* screenplay font, like the titles of the app (style.css) */
.stat, .title, .tag, .more summary, .group-name, .close {
    font-family: "Courier New", monospace;
}

.stat {
    color: #fff;
    font-size: clamp(1.1rem, 2.6vh, 1.7rem);
    font-weight: 700;
    line-height: 1;
    text-transform: uppercase;
}
.title {
    margin: 6px 0 4px 0;
    font-size: clamp(0.6rem, 1.3vh, 0.78rem);
    font-weight: 700;
    text-transform: uppercase;
}
.text {
    color: #999;
    font-size: clamp(0.55rem, 1.15vh, 0.68rem);
    font-weight: 500;
    line-height: 1.35;
    transition: color 0.5s ease-out;
}
.tag {
    display: inline-block;
    margin-top: 6px;
    padding: 1px 5px;
    background: #fff;
    color: #000;
    font-size: 0.55rem;
    font-weight: 900;
    text-transform: uppercase;
}

/* details: a button only shown on the card in the center, with lists of movies */
.more {
    display: none;
    margin-top: 8px;
    color: #ddd;
}
.more summary {
    display: inline-block;
    padding: 1px 6px;
    border: 1px solid #f2f2f2;
    font-size: 0.55rem;
    font-weight: 900;
    text-transform: uppercase;
    cursor: pointer;
    list-style: none;
}
.more summary::-webkit-details-marker { display: none; }
.more[open] summary { background: #f2f2f2; color: #000; }
.groups {
    display: flex;
    gap: 14px;
    max-height: 120px;
    overflow-y: auto;
    margin-top: 6px;
}
.group { flex: 1 1 0; min-width: 0; }
.group-name {
    margin-bottom: 2px;
    padding-bottom: 1px;
    border-bottom: 1px solid #555;
    font-size: 0.5rem;
    font-weight: 900;
    text-transform: uppercase;
    color: #fff;
}
.film {
    font-size: 0.55rem;
    line-height: 1.4;
    color: #ccc;
}

@media (max-width: 640px) {
    .stage { height: auto; min-height: 0; overflow: visible; padding: 60px 14px 14px 14px; perspective: none; }
    .stage:has(#fact-none) .hanger.hanger {
        position: relative; left: auto !important; top: auto !important; width: 100% !important;
        margin-bottom: 14px; transform: none !important; opacity: 1 !important;
        filter: none !important; animation: none !important; cursor: default;
    }
    .stage:has(#fact-none) .hanger.hanger .panel { animation: none !important; transform: none !important; }
    .stage:has(#fact-none) .hanger.hanger .more { display: block; }
    .stage .rig, .stage .arrow, .stage .close, .stage .backdrop { display: none !important; }
    .stat { font-size: 1.5rem; }
    .title { font-size: 0.9rem; }
    .text { font-size: 0.9rem; color: #ccc; }
    .tag, .more summary { font-size: 0.75rem; }
    .group-name { font-size: 0.7rem; }
    .film { font-size: 0.8rem; }
    .groups { flex-direction: column; max-height: none; }
}


/* people who turn off animations in their system settings get a calm page */
@media (prefers-reduced-motion: reduce) {
    .hanger, .rig, .panel { animation: none !important; transition: none !important; }
}
</style>
"""

# -------------------- CARDS --------------------

# One card = (emoji, big number, title, text, result, details)
# result: "pass", "fail" or "mixed"
# details: movie examples, as a list of groups: ("name of the group", ["movie", "movie", ...])
#          use [] when there are no movies to show (then there is no Details button)
# Numbers checked on df_clean_with_3genre.csv (11,030 movies).
cards = [
    (
        "",
        "FAIL",
        "“Les Femmes” fails the test",
        "Despite its title, the 1969 film <i>The Women</i>, starring Brigitte Bardot… "
        "fails the test.",
        "fail",
        [],
    ),
    (
        "🎬",
        "2 / 14",
        "Joel Schumacher, at the bottom of the class",
        "Only 2 out of his 14 films pass the test. Brian De Palma barely competes: "
        "5 out of 15 (<i>Scarface</i> fails).",
        "fail",
        [
            ("Schumacher's passing films", ["Flatliners", "The Client"]),
            ("Schumacher's failing films", ["The Lost Boys", "Falling Down", "Batman Forever",
                                  "Batman & Robin", "Phone Booth", "The Number 23"]),
            ("De Palma's passing films", ["Sisters", "Carrie", "Blow Out", "Femme Fatale", "Passion"]),
            ("De Palma's failing films", ["Scarface", "The Untouchables", "Mission: Impossible",
                                "The Black Dahlia"]),
        ],
    ),
    (
        "🔪",
        "14 / 16",
        "Wes Craven, a surprising horror success",
        "14 out of his 16 films pass the test, including all four <i>Scream</i> films.",
        "pass",
        [
            ("Passes", ["A Nightmare on Elm Street", "The Hills Have Eyes", "Scream 1 to 4", "Red Eye"]),
            ("Fails", ["Swamp Thing (1982)", "Deadly Friend (1986)"]),
        ],
    ),
    (
        "🏳️‍🌈",
        "6 films",
        "Lesbian-themed… and yet a fail",
        "6 out of the 176 films tagged with the keyword “lesbian” fail the test.",
        "fail",
        [
            ("The 6 films", ["She Hate Me (2004)", "Poultrygeist (2006)", "Summerland (2020)",
                              "Christmas at the Ranch (2021)", "Kanojo (2021)", "Crush (2022)"]),
        ],
    ),
    (
        "🌍",
        "18% vs 72%",
        "Best- and worst-performing countries",
        "Hungary ranks last: only 6 out of its 33 films pass the test. "
        "Argentina ranks first: 23 out of 32.",
        "mixed",
        [
            ("Hungary, fails", ["Kontroll", "A torinói ló"]),
            ("Argentina, passes", ["Relatos salvajes", "La historia oficial"]),
        ],
    ),
    (
        "🎞️",
        "1899",
        "A pioneer of early cinema",
        "The earliest film to pass the test is <i>Cendrillon</i> (1899), by Georges Méliès.",
        "pass",
        [],
    ),
    (
        "🧪",
        "FAIL",
        "The Substance fails the test",
        "Demi Moore stands alone on the poster and the film is tagged "
        "“female protagonist”… and no two distinct female characters speak to each other.",
        "fail",
        [],
    ),
    (
        "🔐",
        "0 / 3",
        "The Shawshank Redemption",
        "The film with the most IMDb votes (3.3M) among those failing the test "
        "doesn't even feature two named female characters.",
        "fail",
        [],
    ),
    (
        "🚢",
        "9 / 9",
        "James Cameron: top of the class",
        "All 9 James Cameron films in our dataset pass the test.",
        "pass",
        [
            ("The 9 films", ["The Terminator", "Aliens", "The Abyss", "Terminator 2", "True Lies",
                              "Titanic", "Avatar", "Avatar: The Way of Water", "Avatar: Fire and Ash"]),
        ],
    ),
    (
        "📈",
        "2% → 68%",
        "Over a century of progress",
        "In the 1890s, only 2% of films passed the test. In the 2020s, 68% do.",
        "mixed",
        [],
    ),
    (
        "🗣️",
        "10%",
        "Women talking… about a man",
        "In about 10% of films, two women do talk to each other, "
        "but only about a man.",
        "fail",
        [
            ("Famous examples", ["The Godfather", "The Godfather Part II", "Back to the Future",
                                 "The Shining", "Catch Me If You Can", "Iron Man"]),
        ],
    ),
    (
        "🦸‍♀️",
        "FAIL",
        "“Strong woman”… but weak Bechdel score",
        "<i>The Fantastic Four: First Steps</i> is tagged “strong woman” yet fails the test. "
        "It is one of 4 out of 35 films with this keyword to fail.",
        "fail",
        [
            ("The 4 “strong woman” films that fail", ["Forty Guns (1957)", "Blue Steel (1990)", "Bikur Ha-Tizmoret (2007)",
                              "The Fantastic Four: First Steps (2025)"]),
        ],
    ),
    (
        "💵",
        "71%",
        "Blockbusters",
        "Only 71 out of the 100 highest-grossing films pass the test.",
        "mixed",
        [
            ("Some that fail", ["The Lion King", "Finding Nemo", "The Avengers", "The Dark Knight Rises",
                                "Oppenheimer", "Deadpool & Wolverine", "A Minecraft Movie"]),
        ],
    ),
    (
        "🤠",
        "21% vs 73%",
        "Westerns vs romance",
        "The Western genre has the lowest pass rate (15 out of 72 films), "
        "while romance has the highest pass rate (160 out of 219).",
        "mixed",
        [
            ("Westerns that fail", ["Brokeback Mountain", "Sicario"]),
            ("A western that passes", ["No Country for Old Men"]),
        ],
    ),
    (
        "🤔",
        "6.6%",
        "Disputed ratings",
        "727 out of the 11,030 ratings (6.6%) are marked as “dubious” by bechdeltest.com users.",
        "mixed",
        [
            ("Famous disputed films", ["The Dark Knight", "Inception", "Inglourious Basterds",
                                        "Joker", "GoodFellas", "Terminator 2"]),
        ],
    ),
    (
        "👭",
        "13 / 13",
        "Sisterhood",
        "All 13 films tagged “sisterhood” pass the test.",
        "pass",
        [],
    ),
]

LABELS = {"pass": "Passes", "fail": "Fails", "mixed": "Pass & fail"}

# Where the cards hang: (left %, top %), one spot per card, scattered on purpose.
# Add a spot here if you add a card.
SPOTS = [
    (1, 5), (18, 18), (35, 3), (52, 15), (69, 4), (85, 14),
    (7, 40), (25, 48), (42, 36), (60, 46), (78, 40),
    (3, 70), (21, 76), (39, 66), (57, 74), (75, 68),
]

# A little disorder: each card gets its own tilt, turn and speed
TILTS = [-8, 6, -4, 9, -7, 4, 8, -6, 3, -5]
TURNS = [12, -15, 18, -10, -14, 16, 10, -12, 14, -16]
SPEEDS = [5.0, 6.5, 5.5, 7.0, 6.0, 5.2, 6.8, 5.8, 6.2, 5.6]


def plain_text(text: str) -> str:
    """Text without HTML, for screen readers."""
    return text.replace("<i>", "").replace("</i>", "").replace('"', "'").replace("“", "'").replace("”", "'")


def card_content(card) -> str:
    emoji, stat, title, text, kind, details = card
    html = (
        f'<div class="stat">{stat}</div>'
        f'<div class="title">{emoji} {title}</div>'
        f'<div class="text">{text}</div>'
        f'<span class="tag">{LABELS[kind]}</span>'
    )
    if details:
        groups = ""
        for name, movies in details:
            films = "".join(f'<div class="film">{movie.replace("&", "&amp;")}</div>' for movie in movies)
            groups += f'<div class="group"><div class="group-name">{name}</div>{films}</div>'
        html += f'<details class="more"><summary>Details</summary><div class="groups">{groups}</div></details>'
    return html


def card_html(k: int, card) -> str:
    """One card hanging from the clapperboard. k = its number in `cards`."""
    left, top = SPOTS[k % len(SPOTS)]
    i = k % len(TILTS)
    sway = (
        f"animation-duration:{SPEEDS[i]}s;"
        f"--tilt-a:{TILTS[i]}deg; --tilt-b:{-TILTS[i] / 2}deg;"
        f"--turn-a:{TURNS[i]}deg; --turn-b:{-TURNS[i]}deg;"
    )
    style = f"left:{left}%; top:{top}%; z-index:{20 + k}; animation-delay:{0.2 + k * 0.12:.2f}s;"
    position = f"left:{left}%; top:{top}%; animation-delay:{0.2 + k * 0.12:.2f}s;"
    return (
        # the cables, on the back layer
        f'<div class="rig rig-{k}" style="{position}"><div class="panel" style="{sway}"></div></div>'
        # the card itself
        f'<label for="fact-{k}" class="hanger card-{k}" style="{style}">'
        f'<div class="panel" style="{sway}">'
        f'<div class="face">{card_content(card)}</div>'
        "</div></label>"
    )


def chosen_css(n: int) -> str:
    """For each card: when its radio button is checked, it goes to the center,
    its details button appears, and its own previous / next arrows appear."""
    rules = []
    for k in range(n):
        rules.append(
            f".stage:has(#fact-{k}:checked) .card-{k} {{ opacity:1 !important; filter:none !important;"
            f" z-index:80 !important; left:50% !important; top:50% !important;"
            f" transform:translate(-50%,-50%) scale(2) !important; animation:none !important; }}"
            f".stage:has(#fact-{k}:checked) .card-{k} .panel {{ animation:none !important; }}"
            f".stage:has(#fact-{k}:checked) .card-{k} .text {{ color:#fff !important; }}"
            f".stage:has(#fact-{k}:checked) .card-{k} .more {{ display:block; }}"
            f".stage:has(#fact-{k}:checked) .arrows-{k} {{ display:flex; }}"
            # mouse over the card: its cables stop swinging too
            f".stage:has(.card-{k}:hover) .rig-{k} .panel {{ animation-play-state:paused; }}"
            # details open: the card gets wider and a bit smaller, so everything fits on screen
            f".stage:has(#fact-{k}:checked) .card-{k}:has(.more[open]) {{ width:clamp(280px, 25vw, 440px);"
            f" transform:translate(-50%,-50%) scale(1.6) !important; }}"
        )
    return "<style>" + "".join(rules) + "</style>"


def arrows_html(n: int) -> str:
    """Previous / next arrows for every card (only the chosen card's ones are shown)."""
    html = ""
    for k in range(n):
        prev, nxt = (k - 1) % n, (k + 1) % n
        html += (
            f'<label for="fact-{prev}" class="arrow prev arrows-{k}" title="Previous fact">‹</label>'
            f'<label for="fact-{nxt}" class="arrow next arrows-{k}" title="Next fact">›</label>'
        )
    return html


# -------------------- PAGE --------------------

st.markdown("# Fun facts 🍿")
st.caption(
    "Click on a card to center it, then use the arrows to browse. "
)

n = len(cards)
radios = '<input type="radio" name="fact" id="fact-none" class="fact-radio none" aria-label="No fact selected">'
for k, (emoji, stat, title, text, kind, details) in enumerate(cards):
    label = plain_text(f"{title}. {stat}. {text} {LABELS[kind]}.")
    radios += f'<input type="radio" name="fact" id="fact-{k}" class="fact-radio" aria-label="{label}">'

st.markdown(
    STYLE + chosen_css(n)
    + '<div class="stage">'
    + radios
    + '<label for="fact-none" class="backdrop"></label>'
    + '<div class="clapper"></div>'
    + "".join(card_html(k, card) for k, card in enumerate(cards))
    + arrows_html(n)
    + '<label for="fact-none" class="close" title="Close">✕ Close</label>'
    + "</div>",
    unsafe_allow_html=True,
)

# -------------------- TEXT VERSION --------------------
# Same facts as plain text: easy to read, and works with screen readers.
# One framed block per fact.

ICONS = {"pass": "✅", "fail": "❌", "mixed": "⚖️"}

with st.expander("📝 All fun facts as text"):
    for emoji, stat, title, text, kind, details in cards:
        with st.container(border=True):
            st.subheader(f"{emoji} {title}", anchor = False)
            number = "" if stat == "FAIL" else f"**{stat}** · "
            st.markdown(f"{number}{ICONS[kind]} {LABELS[kind]}")
            st.markdown(text.replace("<i>", "*").replace("</i>", "*"))
            for name, movies in details:
                st.markdown(f"**{name}:** " + ", ".join(movies))
