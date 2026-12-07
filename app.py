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
        st.Page("pages/2.analytics.py", title="Analytics", icon="📈", url_path="/analytics"),
        st.Page("pages/3.predict.py", title="Predict", icon="⚙️", url_path="/predict"),
        st.Page("pages/4.fun_facts.py", title="Fun facts", icon="🍿", url_path="/fun-facts"),
        st.Page("pages/5.hypotheses.py", title="Hypotheses", icon="🔎", url_path="/hypotheses"),
        st.Page("pages/6.model_history.py", title="Model History", icon="📚", url_path="/model-history"),
    ]
)

# Apply global typography
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

pg.run()
