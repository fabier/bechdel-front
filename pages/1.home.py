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

st.image("images/alice_guy.png", width="stretch")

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
