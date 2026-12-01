import streamlit as st
import requests
from streamlit_searchbox import st_searchbox

base_url = f"{st.secrets["API_URL"]}"


# Optional: cache identical search queries for 5 minutes to reduce API load
@st.cache_data(ttl=300)
def fetch_from_api(title: str) -> list[str]:
    if len(title) == 0:
        return []
    response = requests.get(
        f"{base_url}/findMoviesByTitle", params={"title": title}, timeout=5
    )
    response.raise_for_status()
    data = response.json()
    st.text(data)
    return sorted([f"{item["title"]} ({item["year"]})" for item in data])


st.markdown("# Predict ⚙️")
st.markdown("## Please select movie")
selected_value = st_searchbox(
    fetch_from_api,
    placeholder="Type to search...",
    key="searchbox",
    debounce=400,
)

if selected_value:
    params = {}
    response = requests.get(f"{base_url}/predict", params=params)
    result = dict(response.json())

    bechdel_score = result.get("bechdel_score", None)
    bechdel_score_predict = result.get("bechdel_score_predict", None)
    bechdel_score_predict = result.get("certainty_percentage", None)

    st.markdown(
        f"{"✅" if bechdel_score > 0 else "❌"} At least two [named] women in it"
    )
    st.markdown(f"{"✅" if bechdel_score > 1 else "❌"} Who talk to each other")
    st.markdown(f"{"✅" if bechdel_score > 2 else "❌"} About something besides a man")

    if bechdel_score == 3:
        st.success(f"Bechdel test is successful !")
    else:
        st.success(f"Bechdel test is failing !")
