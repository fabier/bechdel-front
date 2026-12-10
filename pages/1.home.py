import streamlit as st
from pathlib import Path
import base64

st.markdown("""
<style>
h1 {
    font-weight: 700 !important;
}

h2, h3 {
    color: #843449 !important;
    font-weight: 700 !important;
}

h3#two-women,
h3#a-conversation,
h3#another-topic {
    color: #171717 !important;
    font-weight: 400 !important;
}
</style>
""", unsafe_allow_html=True)

# Define the project root directory to access local image files
BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------- CINEMA BANNER --------------------

<<<<<<< HEAD
st.image("images/alice_guy.jpg", width="stretch", alt="Alice Guy-Blaché looking through a film camera")
=======
with st.container(horizontal_alignment="center"):
    st.image("images/alice_guy.png", width=550)
>>>>>>> cc593691336fae6c74a92379f5d6d1c60767b613

with st.container(horizontal_alignment="center", key="alice_banner", gap="xxsmall"):
    st.markdown("""
        <style>
        .st-key-alice_banner [data-testid="stCaptionContainer"] {
            text-align: center;
        }
        </style>
    """, unsafe_allow_html=True)

    st.caption("Alice Guy-Blaché — Source: Wallimage (photographer unknown).")

st.markdown('<div style="height: 30px;"></div>', unsafe_allow_html=True)

# -------------------- ANIMATED TITLE --------------------

# Load the animated camera GIF
gif_path = BASE_DIR / "images" / "camera.gif"

# Encode the GIF in base64 to embed it directly in HTML
# This preserves the animation, unlike st.image()
with open(gif_path, "rb") as f:
    gif_base64 = base64.b64encode(f.read()).decode("utf-8")

# Display the animated camera next to the page title
st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 15px;">
        <img src="data:image/gif;base64,{gif_base64}" width="65">
        <h1 style="margin: 0;">The Bechdel Test</h1>
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------- INTRODUCTION --------------------

st.markdown("""
### What is the Bechdel Test?

The Bechdel Test is a tool used to assess the representation
of women in works of fiction, particularly in film.
""")

st.divider()

# -------------------- HISTORICAL BACKGROUND --------------------

st.subheader("Origins of the Test")

# Create a two-column layout for the portrait and historical context
col1, col2 = st.columns([1, 2], gap="medium")

# Left column: Alison Bechdel's portrait and image credits
with col1:
    st.image(
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/79/Alison_Bechdel_8.jpg/1280px-Alison_Bechdel_8.jpg",
        width=220
    )

    st.caption(
        "Alison Bechdel — "
        "[20Nasium26](https://commons.wikimedia.org/wiki/Special:Redirect/page/185782786) — "
        "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)"
    )

# Right column: origins and literary inspiration
with col2:
    st.markdown("""
    The test first appeared in 1985 in *The Rule*, a comic strip
    from Alison Bechdel's *Dykes to Watch Out For*.
    It was based on an idea by her friend Liz Wallace,
    whose inspiration came from Virginia Woolf's essay
    *A Room of One's Own*.
    """)

st.divider()

# -------------------- THE THREE CRITERIA --------------------

st.subheader("Three Criteria")

st.write(
    "To pass the test, a film must meet three criteria."
)

# Display the three criteria in equally sized columns
col1, col2, col3 = st.columns(3)

# Criterion 1: female characters
with col1:
    with st.container(border=True):
        st.caption("CRITERION 01")
        st.markdown("### Two Women")
        st.write("At least two named female characters.")

# Criterion 2: interaction between female characters
with col2:
    with st.container(border=True):
        st.caption("CRITERION 02")
        st.markdown("### A Conversation")
        st.write("These characters talk to each other.")

# Criterion 3: subject of the conversation
with col3:
    with st.container(border=True):
        st.caption("CRITERION 03")
        st.markdown("### Another Topic")
        st.write("They talk about something other than a man.")

st.divider()

# -------------------- HOW FILMS SCORE --------------------
# Numbers computed once on the 11,027 rated films of the dataset (no data loaded here)
SCORES = [
    # (score, label, what it means, % of films, colour of the bar, colour of the text)
    (0, "Fail at step 1", "Fewer than two named women", 10.8, "#F6D9DF", "#171717"),
    (1, "Fail at step 2", "They never talk to each other", 21.4, "#EBB3BE", "#171717"),
    (2, "Fail at step 3", "They only talk about a man", 10.3, "#D47787", "#171717"),
    (3, "Pass", "They talk about something else", 57.5, "#A3223D", "#FFFFFF"),
]

st.subheader("How Do Films Score?")

st.write(
    "Out of 11,027 rated films, a bit more than half pass the test. "
    "Here is where the others stop."
)

# One horizontal bar split into the 4 scores (shades of the main red),
# with a legend under it (the colour is never the only clue)
bar, legend = "", ""
for score, label, meaning, pct, colour, text in SCORES:
    bar += (f'<div style="width:{pct}%; background:{colour}; color:{text}; '
            f'display:flex; align-items:center; justify-content:center; '
            f'font-family:\'Courier New\', monospace; font-weight:700; font-size:15px;">'
            f'{pct:.1f}%</div>')
    legend += (f'<div style="display:flex; align-items:center; gap:8px; font-size:14px;">'
               f'<span style="width:14px; height:14px; border-radius:2px; background:{colour}; '
               f'border:1px solid #D8C6A4; flex-shrink:0;"></span>'
               f'<span><b style="color:#843449;">{label}</b> '
               f'<span style="color:#555555;">· {meaning.lower()}</span></span></div>')

st.markdown(
    f'''
<div style="display:flex; height:42px; border-radius:4px; overflow:hidden;
            border:1px solid #D8C6A4; margin-top:8px;">{bar}</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:6px 24px; margin-top:12px;">{legend}</div>
''',
    unsafe_allow_html=True,
)

st.divider()






# -------------------- LIMITATIONS --------------------

st.markdown("""
<h3 style="display: flex; align-items: center; gap: 12px;">
    <svg width="26" height="26" viewBox="0 0 24 24"
         fill="none" stroke="#A3223D" stroke-width="1.8"
         stroke-linecap="round">
        <circle cx="12" cy="12" r="10"/>
        <line x1="5" y1="5" x2="19" y2="19"/>
    </svg>
    Limitations of the Test
</h3>

Passing the test does not necessarily mean that a film
is feminist, just as failing it does not mean that
a film is sexist.

Nevertheless, the test provides a useful indicator
for studying the representation of women in cinema.
""", unsafe_allow_html=True)


st.divider()

# -------------------- HOW REPRESENTATIVE IS OUR DATA? --------------------
# Share of the IMDb tops that have a Bechdel score in our data
# (computed once on our 108,780-film catalogue, 11,027 with a Bechdel score)
TOPS = [100, 200, 500, 1000]
COVERAGE = {
    "Most-voted films on IMDb": [100.0, 100.0, 99.8, 99.4],
    "Best-rated films on IMDb (25,000+ votes)": [80.0, 74.5, 75.4, 78.8],
}

st.subheader("A biased sample?")

st.write(
    "The Bechdel scores come from bechdeltest.com, where volunteers rate the films they've watched. "
    "So we checked how many of the most-watched and best-rated films on IMDb have a score."
)

header = "".join(f'<th style="text-align:center; padding:6px 10px;">Top {n:,}</th>' for n in TOPS)
rows = ""
for name, shares in COVERAGE.items():
    cells = "".join(
        f'<td style="padding:6px 10px; text-align:center;">'
        f'<div style="font-family:\'Courier New\', monospace; font-weight:700;">{share:.1f}%</div>'
        f'<div style="height:6px; background:#F2E5E8; border-radius:3px; margin-top:4px;">'
        f'<div style="width:{share}%; height:6px; background:#A3223D; border-radius:3px;"></div></div>'
        f'</td>'
        for share in shares
    )
    rows += f'<tr style="border-top:1px solid #D8C6A4;"><td style="padding:6px 10px;">{name}</td>{cells}</tr>'

st.markdown(
    f'''
<table style="width:100%; border-collapse:collapse; font-size:14px; margin-top:8px;">
<caption style="caption-side:bottom; text-align:left; color:#555555; font-size:13px; padding-top:8px;">
Share of each IMDb top that has a Bechdel score in our data.
</caption>
<thead><tr><th style="text-align:left; padding:6px 10px;">IMDb list</th>{header}</tr></thead>
<tbody>{rows}</tbody>
</table>
''',
    unsafe_allow_html=True,
)

st.write(
    "Our dataset covers almost all of the most-voted films on IMDb, "
    "suggesting strong coverage of popular cinema."
    "Coverage of highly rated films is slightly lower (about 3 out of 4). "
    "Almost half of the missing titles are Indian films, while many others are documentaries, "
    "highlighting potential biases in the Bechdel Test database."
)
