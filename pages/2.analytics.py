import streamlit as st

st.markdown("# Analytics 📈")

col1, col2 = st.columns(2)
with col1:
    st.image("images/influence_average_reviews.png", caption="Taux de réussite par note IMDb")
with col2:
    st.image("images/influence_real.png", caption="Taux de réussite par réalisateur")

col3, col4 = st.columns(2)
with col3:
    st.image("images/influence_pays.png", caption="Taux de réussite par pays")

with col4:
    st.image("images/influence_budget.png", caption="Taux de réussite par budget")
