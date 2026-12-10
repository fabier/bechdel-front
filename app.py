import streamlit as st

st.set_page_config(page_title="Bechdel Test", page_icon="🎥", layout="wide")
st.sidebar.caption("Navigation")

pg = st.navigation(
    [
        st.Page(
            "pages/1.home.py",
            title="Bechdel Test",
            icon="🎥",
            default=True,
            url_path="/",
        ),
        st.Page("pages/2.investigation.py", title="Investigation", icon="🔎", url_path="/investigation"),
        st.Page("pages/3.fun_facts.py", title="Fun facts", icon="🍿", url_path="/fun-facts"),
        st.Page("pages/4.predictions.py", title="Predictions", icon="💻", url_path="/predictions"),
        st.Page("pages/5.model_history.py", title="Model Experiments", icon="📊", url_path="/model-history"),
        st.Page("pages/6.whos_who.py", title="Who's Who", icon="👀", url_path="/whos-who"),
        st.Page("pages/7.play.py", title="Your Turn to Play", icon="🎲", url_path="/play"),
        st.Page("pages/8.contact.py", title="Contact", icon="🔗", url_path="/contact"),
        ]
)

# Apply global typography
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Remove the big empty margin at the top of every page
st.markdown(
    """
    <style>
    .stApp [data-testid="stMainBlockContainer"].block-container {
        max-width: 100% !important;
        padding-top: 2rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

pg.run()
