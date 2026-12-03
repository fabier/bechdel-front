import streamlit as st

# -------------------- HYPOTHESES --------------------
# One hypothesis = (title, hypothesis, why we thought so, how we check)

themes = [
    (
        "🗓️ Time",
        [
            (
                "Pass rate over the years",
                "The share of movies passing the test goes up over the years.",
                "Women are more and more present in front of and behind the camera, "
                "and their representation is more and more discussed.",
                "We compute the pass rate for each decade.",
            ),
            (
                "Big events (WWII, Hays Code, Netflix, #MeToo)",
                "Some big events create peaks in the pass rate.",
                "World War II: men are at the front, so movies talk more about the women who stayed home. "
                "End of the Hays Code (1968): more freedom in the scripts. "
                "Netflix: new producers, maybe more open to diversity. "
                "#MeToo (2017): a strong awakening in the movie industry.",
                "We compare the pass rate before, during and after each period, "
                "and Netflix movies with other recent movies.",
            ),
            (
                "Remakes vs originals",
                "Recent remakes pass the test more than the original movies.",
                "A remake rewrites the story with the eyes of its time, so with more room for female characters.",
                "We find the titles released in several different years, "
                "then compare the first version with the latest one.",
            ),
        ],
    ),
    (
        "🎭 Genres",
        [
            (
                "History, war, biopics",
                "History movies, war movies and biopics don't pass the test much.",
                "They often tell the life of kings, generals, soldiers or great men.",
                "We compute the pass rate of each genre and compare it with the average.",
            ),
            (
                "Action, adventure, thriller, crime",
                "Action, adventure, thriller and crime movies don't pass the test much "
                "(70 to 80% of action movies fail).",
                "The heroes are mostly men. These movies are easily seen as “movies for men”.",
                "We compute the pass rate of each genre, and for crime movies, "
                "we look at which criterion they stop at.",
            ),
            (
                "Romcoms and drama",
                "Romantic comedies had bad results in the past and are better since the 2000s. "
                "Drama is one of the genres that passes the most (around 65%).",
                "Romcoms have many female characters, but their conversations are often about a man. "
                "Dramas leave more room for the relationships between characters.",
                "We compute the pass rate of romcoms for each decade, look at which criterion they fail, "
                "and compute the pass rate of dramas.",
            ),
            (
                "Horror, sci-fi, fantasy",
                "Sci-fi and fantasy movies pass quite well, especially the recent ones. "
                "We also wondered where horror stands compared with the average.",
                "Recent sci-fi and fantasy movies put more heroines forward. "
                "In horror, the girl who survives (the “final girl”) and her friends are often at the center of the story.",
                "We compute the pass rate of horror, and of sci-fi and fantasy over time.",
            ),
            (
                "Animation and Disney",
                "Animation is an interesting genre to dig into, "
                "and classic Disney movies probably don't pass the test very well.",
                "In classic Disney movies, the heroine is often the only important woman among male characters, "
                "and her story is about the prince.",
                "We compute the pass rate of animated movies, then of Disney movies, "
                "and compare them with the average.",
            ),
            (
                "Westerns and sport",
                "Westerns (and spaghetti westerns) and sport movies are among the worst genres.",
                "These are very male worlds: cowboys, teams of men, stories of fathers and sons.",
                "We compute the pass rate of each genre and compare it with the average.",
            ),
            (
                "Documentaries",
                "Documentaries are a special case.",
                "The test was made for fiction. A documentary doesn't always have named characters "
                "talking to each other: most of the time, people talk to the camera (interviews).",
                "We compute their pass rate and the share of documentaries "
                "with at least two named women (criterion 1).",
            ),
        ],
    ),
    (
        "🌍 Country & money",
        [
            (
                "Countries and languages",
                "Our data is mostly American, and the spoken language follows the same trends as the country.",
                "The bechdeltest.com website is mostly used by English speakers. "
                "A country and its language share the same movie culture.",
                "We compute the share of American movies, then the pass rate by country and by language "
                "(keeping only those with enough movies).",
            ),
            (
                "Filming location",
                "The filming location has no impact.",
                "The location is mostly a practical choice (costs, sets, funding) made once the script is written. "
                "The characters and dialogues are already set.",
                "We compare movies shot in the United States with movies shot elsewhere.",
            ),
            (
                "Production companies",
                "The size of the production company changes the result of the test.",
                "Big studios bet on “safe” movies for a wide audience, often with a male hero. "
                "Small companies take more risks and tell other stories.",
                "We compare the pass rate of big studios (Warner, Universal, Disney…) with other companies.",
            ),
            (
                "Budget and box office",
                "Big budget movies and box office hits pass the test less.",
                "Blockbusters are often action or superhero movies, with a male hero.",
                "We compute the pass rate by budget range. For the box office, we compare each movie "
                "with the movies released the same year, so inflation doesn't get in the way.",
            ),
        ],
    ),
    (
        "⭐ Audience",
        [
            (
                "Ratings",
                "The higher a movie's rating, the less it passes the test.",
                "Many highly rated “great classics” are centered on men.",
                "We compute the pass rate by IMDb rating range, and the correlation between the rating and the test.",
            ),
            (
                "Popularity (number of votes)",
                "The most popular movies (the ones with the most votes) pass the test less.",
                "The most watched movies are often blockbusters and cult movies, mostly led by men.",
                "We compute the pass rate by range of IMDb votes.",
            ),
            (
                "Age rating (MPA)",
                "Movies rated 18+ don't pass the test much.",
                "They are often violent movies (action, war, gangsters).",
                "We compute the pass rate for each rating (G, PG, PG-13, R…).",
            ),
        ],
    ),
    (
        "🎬 Crew & cast",
        [
            (
                "Women directors and writers",
                "There are few women directors in our data, "
                "and the pass rate is the same for movies directed by women and by men.",
                "The movie industry is very male. We thought women directors had to adapt to its codes to succeed, "
                "and so made movies quite close to the ones made by men.",
                "We count the movies directed by women and by men, then compare their pass rates "
                "(also by decade, and for writers).",
            ),
            (
                "Women in the cast",
                "The more women in the cast, the more movies pass the test.",
                "More female characters means more chances that two of them talk to each other.",
                "We compute the share of women among the top 10 actors of each movie, then the pass rate by range.",
            ),
            (
                "Actors and actresses",
                "Some actors and actresses are almost always on the same side "
                "(for example Brad Pitt on one side, Kate Winslet on the other). "
                "Isabelle Huppert's movies don't pass the test much.",
                "Actors and actresses often choose the same kind of roles throughout their career.",
                "For each name, we compute the pass rate of the movies where they are among the top 5 billed.",
            ),
        ],
    ),
    (
        "🧩 Content",
        [
            (
                "Synopsis and keywords",
                "The synopsis and the keywords say a lot about the result of the test.",
                "If the summary talks about a woman (“she”, “her”) or a female friendship, "
                "the movie has a good chance to pass.",
                "We compare movies whose synopsis contains “she” or “her” with the others, "
                "and compute the pass rate of some keywords.",
            ),
            (
                "Book adaptations",
                "Book adaptations pass the test more.",
                "Novels leave more room for the characters and their relationships.",
                "We compute the pass rate of movies with the keyword “based on novel or book”.",
            ),
            (
                "Duration",
                "The longer the movie, the more chances for two women to talk.",
                "More time means more scenes and more dialogues.",
                "We compute the pass rate by duration range (careful: the duration is in seconds in the dataset).",
            ),
        ],
    ),
]

# -------------------- ANSWERS --------------------
# The real answer of each hypothesis: "true" or "false".
# For now every answer is "false" by default.
# When you know an answer, add it here with the title of the hypothesis, for example:
# ANSWERS = {"Pass rate over the years": "true"}
ANSWERS = {}

# What the visitor clicked, kept between reruns: {title: "true" or "false"}
if "votes" not in st.session_state:
    st.session_state["votes"] = {}
votes = st.session_state["votes"]


def quiz(title: str) -> None:
    """True / False buttons, then the correction once the visitor has answered."""
    answer = ANSWERS.get(title, "false")
    if title not in votes:
        st.markdown("**Did the data prove us right?**")
        col_true, col_false, _ = st.columns([1, 1, 4])
        if col_true.button("✅ True", key=f"true-{title}", width="stretch"):
            votes[title] = "true"
            st.rerun()
        if col_false.button("❌ False", key=f"false-{title}", width="stretch"):
            votes[title] = "false"
            st.rerun()
    else:
        if votes[title] == answer:
            st.success(f"Well done! The answer is **{answer.upper()}**.")
        else:
            st.error(f"Not quite… The answer is **{answer.upper()}**.")
        st.caption("The detailed answer, with charts, is coming soon.")


# -------------------- PAGE --------------------

st.markdown("# Our hypotheses 🔎")
st.write(
    "Before looking at the data, our team wrote down what we expected to find. "
    "For each hypothesis, **you decide**: did the data prove us right?"
)

tabs = st.tabs([name for name, hypotheses in themes])

for tab, (name, hypotheses) in zip(tabs, themes):
    with tab:
        for title, hypothesis, why, how in hypotheses:
            with st.container(border=True):
                # anchor=False: no link icon next to the title
                st.subheader(title, anchor=False)
                st.markdown(f"**Hypothesis:** {hypothesis}")
                st.markdown(f"**Why we thought so:** {why}")
                st.markdown(f"**How we check:** {how}")
                quiz(title)
