import streamlit as st
import requests
from streamlit_searchbox import st_searchbox

base_url = f"{st.secrets["API_URL"]}"

movies = None


def formatMovie(movie):
    return f"{movie["title"]} ({movie["year"]})"


# Optional: cache identical search queries for 5 minutes to reduce API load
@st.cache_data(ttl=300)
def fetch_from_api(title: str) -> list[str]:
    if len(title) == 0:
        movies = []
    else:
        response = requests.get(
            f"{base_url}/findMoviesByTitle", params={"title": title}, timeout=5
        )
        response.raise_for_status()
        movies = response.json()
        # st.text(movies)
    return sorted([(formatMovie(movie), movie) for movie in movies])


st.markdown("# Predict ⚙️")
st.markdown("## Please select movie")
selected_value = st_searchbox(
    fetch_from_api, placeholder="Type to search...", debounce=400
)

if selected_value:
    movie_year = selected_value["year"]
    params = {"year": movie_year}
    response = requests.get(f"{base_url}/predict", params=params)
    result = dict(response.json())

    bechdel_score = int(result.get("bechdel_score", None))
    bechdel_score_predict = result.get("bechdel_score_predict", None)
    probability = result.get("probability", None)

    st.markdown(
        f"{"✅" if bechdel_score > 0 else "❌"} At least two [named] women in it"
    )
    st.markdown(f"{"✅" if bechdel_score > 1 else "❌"} Who talk to each other")
    st.markdown(f"{"✅" if bechdel_score > 2 else "❌"} About something besides a man")

    if bechdel_score == 3:
        st.success(f"✅ Bechdel test is successful ! 👍")
    else:
        st.success(f"‼️ Bechdel test is failing !")
