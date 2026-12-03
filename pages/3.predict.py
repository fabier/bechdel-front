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
.criterion { min-height: 190px; }
[data-testid="stImage"] img {
    border-radius: 5px;
    box-shadow: 0 4px 12px #0002;
}
</style>
""", unsafe_allow_html=True)


# API requests

@st.cache_data(ttl=300, show_spinner=False)
def fetch(endpoint, params=None):
    response = requests.get(
        f"{BASE_URL}/{endpoint}", params=params, timeout=30
    )
    response.raise_for_status()
    return response.json()


def search_movies(query):
    if not query.strip():
        return []

    options = []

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


def show_bechdel(score, predicted=False):
    for index, (column, (title, description)) in enumerate(
        zip(st.columns(3), CRITERIA), start=1
    ):
        status = "❔ Unknown" if score is None else (
            "✓ Passed" if score >= index else "✕ Not passed"
        )
        color = "#685D59" if score is None else (
            "#326448" if score >= index else "#A3223D"
        )

        with column:
            st.markdown(f"""
<div class="criterion">
    <div class="movie-label">Criterion {index:02d}</div>
    <h3>{title}</h3>
    <p>{description}</p>
    <strong style="color:{color}">{status}</strong>
</div>
""", unsafe_allow_html=True)

    source = "The model predicts that this film" if predicted else "This film"

    if score is None:
        st.info("This film has no recorded Bechdel score in our catalog.")
        st.link_button("Evaluate this film", "https://bechdeltest.com/")
    elif score == 3:
        st.success(f"3/3 — {source} passes the Bechdel test.")
    else:
        st.error(f"{score}/3 — {source} does not pass the Bechdel test.")


# Main page

st.caption("MOVIE EXPLORER / BECHDEL PREDICTION")
st.title("Predict")
st.write("Explore a movie and discover its known and predicted Bechdel score.")

selected = st_searchbox(
    search_movies,
    placeholder="Search by movie title or IMDb ID...",
    debounce=400
)

if selected:
    imdb_id = selected["imdb_id"]

    try:
        movie = fetch(f"movie/{imdb_id}")
    except (requests.RequestException, ValueError):
        st.error("Movie details are currently unavailable.")
        st.stop()

    # Movie details

    st.divider()
    left, right = st.columns([1, 2.2])

    with left:
        if movie.get("poster_url"):
            st.image(movie["poster_url"], use_container_width=True)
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
    <div class="movie-label">Global ranking</div>
    <h3>{ranking}</h3>
    <small>{total}</small>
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

    # Recorded Bechdel score

    st.divider()
    st.caption("01 / RECORDED RESULT")
    st.subheader("The Bechdel Test — Known Score")

    show_bechdel(movie.get("bechdel_rating"))

    if movie.get("dubious") == 1:
        st.warning("The recorded rating has been flagged as disputed.")

    # Predicted Bechdel score

    st.divider()
    st.caption("02 / MACHINE LEARNING")
    st.subheader("The Bechdel Test — Predicted Score")

    try:
        result = fetch("predict", {"imdb_id": imdb_id})
        score = result.get("bechdel_score_predicted")
        confidence = result.get("probability_prediction")

        if score in range(4):
            show_bechdel(score, predicted=True)

            if confidence is not None and 0 <= confidence <= 1:
                st.metric("Model confidence", f"{confidence:.1%}")
                st.progress(float(confidence))
                st.caption("Estimated probability of the predicted score.")
        else:
            st.warning("Prediction unavailable.")

    except (requests.RequestException, ValueError):
        st.warning("Prediction service temporarily unavailable.")
