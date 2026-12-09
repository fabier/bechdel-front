import streamlit as st

st.set_page_config(page_title="Bechdel Test", page_icon="🎥", layout="centered")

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
        st.Page("pages/4.predict.py", title="Predict", icon="⚙️", url_path="/predict"),
        st.Page("pages/5.model_history.py", title="Model Experiments", icon="📊", url_path="/model-history"),
        st.Page("pages/6.id_cards.py", title="ID Cards", icon="🪪", url_path="/id-cards"),
        st.Page("pages/4.predict.py", title="Prediction", icon="💻", url_path="/prediction"),
        st.Page("pages/5.model_history.py", title="Model Experiments", icon="📊", url_path="/model-history"),
        st.Page("pages/6.whos_who.py", title="Who's Who", icon="👀", url_path="/whos-who"),
        ]
)

# Apply global typography
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

pg.run()
