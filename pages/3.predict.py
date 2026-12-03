import streamlit as st
import requests
from streamlit_searchbox import st_searchbox

base_url = f"{st.secrets["API_URL"]}"

movies = None


def formatMovie(movie):
    title = movie.get("title")
    year = movie.get("year", 0)
    return title if year == 0 else f"{title} ({int(year)})"


# Optional: cache identical search queries for 5 minutes to reduce API load
@st.cache_data(ttl=300)
def fetch_from_api(title: str) -> list[str]:
    if len(title) == 0:
        movies = []
    else:
        response = requests.get(f"{base_url}/findMoviesByTitle", params={"title": title}, timeout=5)
        response.raise_for_status()
        movies = response.json()
        # st.text(movies)
    return sorted([(formatMovie(movie), movie) for movie in movies])


st.markdown("# Predict ⚙️")
st.markdown("## Please select movie")
selected_value = st_searchbox(fetch_from_api, placeholder="Type to search...", debounce=400)

if selected_value:
    movie_year = selected_value.get("year")
    movie_imdb_id = selected_value.get("imdb_id")
    movie_poster_url = selected_value.get("poster_url")

    if movie_poster_url:
        st.image(movie_poster_url, width=200)

    params = {"imdb_id": movie_imdb_id}

    response = requests.get(f"{base_url}/predict", params=params)
    result = dict(response.json())

    bechdel_score = result.get("bechdel_real_score", None)
    bechdel_score = int(bechdel_score) if bechdel_score is not None else None
    bechdel_score_predict = int(result.get("bechdel_score_predicted", None))
    probability = result.get("probability_prediction", None)

    st.subheader("Model Prediction 🤖")
    if bechdel_score_predict is not None:
        proba_text = f" (Confidence of the model: {probability:.0%})" if probability is not None else ""

        st.markdown(f"{'✅' if bechdel_score_predict > 0 else '❌'} At least two [named] women in it")
        st.markdown(f"{'✅' if bechdel_score_predict > 1 else '❌'} Who talk to each other")
        st.markdown(f"{'✅' if bechdel_score_predict > 2 else '❌'} About something besides a man")

        if bechdel_score_predict == 3:
            st.success(f"✅ Bechdel test predicted as successful! 👍{proba_text}")
        else:
            st.error(f"‼️ Bechdel test predicted as failing! (Score: {bechdel_score_predict}/3){proba_text}")

    st.divider()
    st.subheader("Real Bechdel Score 🎬")
    if bechdel_score >= 0:
        st.markdown(f"{'✅' if bechdel_score > 0 else '❌'} At least two [named] women in it")
        st.markdown(f"{'✅' if bechdel_score > 1 else '❌'} Who talk to each other")
        st.markdown(f"{'✅' if bechdel_score > 2 else '❌'} About something besides a man")

        if bechdel_score == 3:
            st.success("✅ Real Bechdel test is successful! 👍")
        else:
            st.error(f"‼️ Real Bechdel test is failing!")
    else:
        st.info("❓ Real Bechdel test is unknown at the moment...")
