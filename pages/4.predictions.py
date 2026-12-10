import streamlit as st
import requests

from html import escape
from streamlit_searchbox import st_searchbox

BASE_URL = st.secrets["API_URL"].rstrip("/")

CRITERIA = [
    ("Two Women", "At least two named female characters."),
    ("A Conversation", "These characters talk to each other."),
    ("Another Topic", "They talk about something other than a man."),
]

# Page styling

st.markdown("""
<style>
.movie-label {
    color: #A3223D;
    font: 12px "Courier New", monospace;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-top: 12px;
}
.movie-value { font-size: 15px; line-height: 1.5; }
.movie-ranking, .criterion {
    background: radial-gradient(ellipse, #FAF5EA, #F4EDDF, #E3D4BC);
    border: 1px solid #E3D4BC;
    border-radius: 5px;
    padding: 15px;
}
.movie-ranking { text-align: center; }
.criterion { min-height: 150px; margin-bottom: 5px; }
.criterion h3 { font-size: 20px; margin: 5px 0; }
.criterion p { font-size: 14px; margin-bottom: 8px; }
[data-testid="stImage"] img {
    border-radius: 5px;
    box-shadow: 0 4px 12px #0002;
}

@media (max-width: 640px) {
    [data-testid="stImage"] img { max-width: 220px; margin: 0 auto; display: block; }
    .st-key-compare [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: 8px !important; }
    .st-key-compare [data-testid="stColumn"] { min-width: 0 !important; width: 50% !important; flex: 1 1 0 !important; }
    .st-key-compare h3 { font-size: 1.05rem !important; }
    .criterion { min-height: 0; padding: 10px; }
    .criterion h3 { font-size: 15px !important; }
    .criterion p { font-size: 12px; }
    .st-key-compare [data-testid="stMetricValue"] { font-size: 1.6rem; }
}

</style>
""", unsafe_allow_html=True)


# API requests

@st.cache_data(ttl=300, show_spinner=False)
def fetch(endpoint, params=None):
    response = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def search_movies(query):
    if not query.strip():
        return []

    options = []

    with search_status.spinner(""):
        for movie in fetch("findMoviesByTitle", {"title": query}):
            original = movie.get("original_title") or movie["title"]
            title = movie.get("title") or original
            label = f"{original} ({movie['year']})"

            if title.casefold() != original.casefold():
                label += f" — {title}"

            options.append((label, movie))

    return options


# Display helpers

def show_field(label, value):
    if isinstance(value, list):
        value = ", ".join(value)

    st.markdown(f"""
<div class="movie-label">{escape(label)}</div>
<div class="movie-value">{escape(str(value or "Unknown"))}</div>
""", unsafe_allow_html=True)


def show_criterion(index, title, description, score, predicted=False):
    if score is None:
        status = "? Unavailable" if predicted else "? Not evaluated"
        color = "#685D59"
    elif score >= index:
        status, color = "✓ Passed", "#326448"
    else:
        status, color = "✕ Not passed", "#A3223D"

    st.markdown(f"""
<div class="criterion">
    <div class="movie-label">Criterion {index:02d}</div>
    <h3>{title}</h3>
    <p>{description}</p>
    <strong style="color:{color}">{status}</strong>
</div>
""", unsafe_allow_html=True)


def show_result(score, predicted=False):
    if score is None:
        if predicted:
            st.warning("Prediction unavailable.")
        else:
            st.info("This film has no recorded Bechdel score in our catalog.")
            st.link_button("Evaluate this film", "https://bechdeltest.com/add/")
    elif score == 3:
        st.success("3/3 — Predicted pass." if predicted else "3/3 — Passed the Bechdel test.")
    else:
        st.error(f"{score}/3 — Predicted fail." if predicted else f"{score}/3 — Failed the Bechdel test.")


# Main page

st.markdown("# Predictions")
st.write("Explore a movie and discover its known and predicted Bechdel score.")

search_status = st.empty()

searchbox_options = st.session_state.get("searchbox", {}).get("options_js", [])
selected = st_searchbox(
    search_movies,
    placeholder="Search by movie title or IMDb ID...",
    style_overrides={
        "searchbox": {
            "optionEmpty": "hidden",
            "menuList": {"display": "none"} if not searchbox_options else None,
        }
    },
    debounce=250,
)

if selected:
    imdb_id = selected["imdb_id"]

    try:
        movie = fetch(f"movie/{imdb_id}")
    except (requests.RequestException, ValueError):
        st.error("Movie details are currently unavailable.")
        st.stop()

    # Movie details
    left, right = st.columns([1, 2.2])

    with left:
        if movie.get("poster_url"):
            st.image(movie["poster_url"], use_container_width=True, alt=f"Poster of {selected['title']}")
        else:
            st.info("Poster unavailable.")

        rating = movie.get("rating_global")
        rank = movie.get("movie_rank")
        total = movie.get("ranked_movies_total")

        rating = f"{rating:.2f} / 10" if rating is not None else "Not rated"
        ranking = f"#{rank:,}" if rank is not None else "Not ranked"
        total = f"out of {total:,} movies" if rank is not None and total else ""

        st.markdown(f"""
<div class="movie-ranking">
    <div class="movie-label">Average rating</div>
    <h3 style="color:#721D32">★ {rating}</h3>
    <hr>
    <div class="movie-label">Weighted ranking</div>
    <h3>{ranking}</h3>
    <small>{total}</small>
    <div><small>Adjusted by vote count</small></div>
</div>
""", unsafe_allow_html=True)

    with right:
        original = movie.get("original_title") or selected["title"]
        title = selected.get("title") or original

        st.header(original)

        if title.casefold() != original.casefold():
            st.markdown(f"*{title}*")

        countries = movie.get("country_origin") or []
        if isinstance(countries, list):
            countries = ", ".join(countries)

        st.caption(f"{movie['year']} • {countries}")

        show_field("Director", movie.get("directors"))
        show_field("Production", movie.get("productions"))
        show_field("Starring", movie.get("top5_cast"))
        show_field("Synopsis", movie.get("description"))

    # Compare recorded and predicted scores criterion by criterion.

    st.divider()
    st.caption("01 / BECHDEL TEST COMPARISON")
    st.subheader("The Bechdel Test")

    known_score = movie.get("bechdel_rating")
    predicted_score, confidence = None, None
    prediction_error = None

    with st.spinner("Generating prediction... Please wait..."):
        try:
            result = fetch("predict", {"imdb_id": imdb_id})
            predicted_score = result.get("bechdel_score_predicted")
            confidence = result.get("probability_prediction")
            if predicted_score not in range(4):
                predicted_score = None
        except requests.HTTPError as error:
            if error.response is not None and error.response.status_code == 422:
                prediction_error = "The model cannot predict this movie with the available data."
            else:
                prediction_error = "Prediction service temporarily unavailable."
        except (requests.RequestException, ValueError):
            prediction_error = "Prediction service temporarily unavailable."

    with st.container(key="compare"):
        left, right = st.columns(2)
        left.subheader("Bechdel Test")
        right.subheader("Our Prediction")

        for index, (title, description) in enumerate(CRITERIA, start=1):
            left, right = st.columns(2)
            with left:
                show_criterion(index, title, description, known_score)
            with right:
                show_criterion(index, title, description, predicted_score, predicted=True)

        left, right = st.columns(2)
        with left:
            show_result(known_score)
            if movie.get("dubious") == 1:
                st.warning("The recorded rating has been flagged as disputed.")

        with right:
            if prediction_error:
                st.warning(prediction_error)
            else:
                show_result(predicted_score, predicted=True)
            if predicted_score is not None and isinstance(confidence, (int, float)) and 0 <= confidence <= 1:
                st.metric("Model confidence", f"{confidence:.1%}")
                st.progress(float(confidence))
                st.caption("Estimated probability of the predicted score.")

    st.caption("Criterion statuses are derived from the overall Bechdel score, not independent criterion predictions.")
