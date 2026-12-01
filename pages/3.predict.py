import streamlit as st
import requests

st.markdown("# Predict ⚙️")

st.markdown("## <Movie title>")

url = f"{st.secrets["API_URL"]}/predict"

params = {}
response = requests.get(url, params=params)
result = dict(response.json())


bechdel_score = result.get("bechdel_score", None)
bechdel_score_predict = result.get("bechdel_score_predict", None)
bechdel_score_predict = result.get("certainty_percentage", None)


st.markdown(f"{"✅" if bechdel_score > 0 else "❌"} At least two [named] women in it")
st.markdown(f"{"✅" if bechdel_score > 1 else "❌"} Who talk to each other")
st.markdown(f"{"✅" if bechdel_score > 2 else "❌"} About something besides a man")

if bechdel_score == 3:
    st.success(f"Bechdel test is successful !")
else:
    st.success(f"Bechdel test is failing !")
