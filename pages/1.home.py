import streamlit as st
from pathlib import Path
import base64

BASE_DIR = Path(__file__).resolve().parent.parent

# Bannière
st.image(
    str(BASE_DIR / "images" / "cinema.png"),
    width="stretch"
)

# Chargement du GIF animé
gif_path = BASE_DIR / "images" / "camera.gif"

with open(gif_path, "rb") as f:
    gif_base64 = base64.b64encode(f.read()).decode("utf-8")

# Titre avec caméra animée
st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 15px;">
        <img src="data:image/gif;base64,{gif_base64}" width="65">
        <h1 style="margin: 0;">Le test de Bechdel</h1>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("""
### Qu'est-ce que le test de Bechdel ?

Le test de Bechdel est un outil permettant d'évaluer
la représentation des femmes dans les œuvres de fiction,
notamment au cinéma.
""")

st.divider()

st.subheader("Les origines du test")

col1, col2 = st.columns([1, 2], gap="medium")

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

with col2:
    st.markdown("""
    Le test apparaît en 1985 dans *La Règle*, une planche
    de la bande dessinée *Dykes to Watch Out For*
    d'Alison Bechdel, inspirée d'une idée de son amie
    Liz Wallace, elle-même inspirée par Virginia Woolf
    et son essai *Une chambre à soi*.
    """)

st.divider()

st.subheader("Les trois critères")

st.write(
    "Pour réussir le test, un film doit remplir trois conditions."
)

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.caption("CRITÈRE 01")
        st.markdown("### Deux femmes")
        st.write("Au moins deux personnages féminins nommés.")

with col2:
    with st.container(border=True):
        st.caption("CRITÈRE 02")
        st.markdown("### Un dialogue")
        st.write("Ces personnages se parlent.")

with col3:
    with st.container(border=True):
        st.caption("CRITÈRE 03")
        st.markdown("### Un autre sujet")
        st.write("Elles parlent d'autre chose que d'un homme.")

st.divider()

st.markdown("""
### Les limites du test

Réussir le test ne signifie pas nécessairement qu'un film
est féministe, tout comme échouer ne signifie pas
qu'il est sexiste.

Le test constitue néanmoins un indicateur intéressant
pour étudier la représentation des femmes au cinéma.
""")
