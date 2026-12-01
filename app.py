import streamlit as st

st.set_page_config(page_title="Bechdel Test", page_icon="🎥", layout="centered")

st.sidebar.markdown("🎥 Bechdel Test")
st.sidebar.caption("Navigation")

pg = st.navigation(
    [
        st.Page("pages/1.home.py", title="Bechdel Test", icon="🎥", default=True),
        st.Page("pages/2.analytics.py", title="Analytics", icon="📈"),
        st.Page("pages/3.predict.py", title="Predict", icon="⚙️"),
    ]
)

pg.run()
