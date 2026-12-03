import streamlit as st

st.set_page_config(page_title="Analytics - Bechdel Project", layout="wide")

st.title("📈 Exploratory Data Analysis")
st.markdown(
    "Discover the key historical, cultural, and industry drivers behind **Bechdel Test** pass rates across our movie dataset."
)
st.divider()

tab_time, tab_genres, tab_industry, tab_nlp = st.tabs([
    "⏳ Timeline",
    "🎭 Genres & Rating",
    "🎬 Casting & Productions",
    "💬 Keywords & Semantics"
])

# ==========================================
# TAB 1: TIMELINE
# ==========================================
with tab_time:
    with st.container(border=True):
            st.subheader("Overall evolution through time of the Bechdel test rate:")
            st.markdown(
                """
                We can see a high volatility before 1930 due to small sample sizes, followed by wide fluctuations between 1930 and 1980 (averaging around 40–60% pass rate), before stabilizing into a steady, near-linear upward trend up to ~70% today.
                """
            )
            st.image("images/overall_timeline.png", use_container_width=True)

    with st.container(border=True):
        st.subheader("Main historical events explaining variations:")
        st.markdown(
            """
            * **Before 1934:** **55.5%** of films fail at Score 0 (fewer than two named women), yet **22.6%** pass all three criteria.
            * **Establishment of Hays Code:** Written in 1930, the Hays Code was a **strict Hollywood self-censorship system** enforcing moral guidelines that heavily restricted how women's independence, sexuality, and relationships were portrayed on screen.
            * **Hays Code Era & WWII (1934–1967):** Pass rates surged during WWII to a **71%** peak in 1945 due to female-driven wartime cinema, before plunging by 30 points to **41%** in 1946 upon the post-war return of male leads.
            * **Pre- vs. Post-#MeToo Era (2010–2025):** While the first criteria (at least 2 named women in the movie) was already quite high (~93%), post-#MeToo progress is driven by **the second criterion of the Bechdel Test**, where the likelihood of two named women talking to each other jumped by **nearly 5 points** (from **77.1%** to **82.0%**).
            """
        )
        st.image("images/timeline_exploration.png", use_container_width=True)

# ==========================================
# TAB 2: GENRES & RATING
# ==========================================
with tab_genres:
    st.subheader("Pass Rate by Genre & Generation")
    with st.container(border=True):
        col_img, col_txt = st.columns([2.2, 1], vertical_alignment="center")
        with col_img:
            st.image("images/bechdel-by-genre-and-generation.png", use_container_width=True)
        with col_txt:
            st.markdown(
                """
                * Across almost every genre, **Gen Alpha (2013+)** achieves the highest pass rates.
                * Action jumped from **10.5%** (Silent Generation) to **56.4%** (Gen Alpha), while Sci-Fi rose from **22.8%** (Baby Boomers) to **62.9%**.
                * **Western** remains the lowest-performing genre overall (**31.2%** in Gen Alpha, **13.0%** in Gen X).
                """
            )

    with st.container(border=True):
        st.subheader("Genre Combinations")
        col_img, col_txt = st.columns([2.2, 1], vertical_alignment="center")
        with col_img:
            st.image("images/bechdel-by-genre-combination.png", use_container_width=True)
        with col_txt:
            st.markdown(
                """
                * **Horror + Mystery (73.1%)** and **Horror + Thriller (71.4%)** lead all genre pairings.
                * **Action + Crime** produces the lowest pass rate (**37.3%** across 502 films), followed closely by **Action + Drama (38.7%)**.
                """
            )

    with st.container(border=True):
        st.subheader("The IMDb Rating 'Paradox'")
        col_img, col_txt = st.columns([1.4, 1], vertical_alignment="center")
        with col_img:
            st.image("images/influence_average_reviews.png", use_container_width=True)
        with col_txt:
            st.markdown(
                """
                Higher audience ratings do **not** correlate with better female representation (through Bechdel Test):
                * Movies rated in average **8–9** drop to a **43%** pass rate, and **9–10** fall to **29%**. Although, there are only a few movies that are rated that high, and usually it is quite old movies (that can explain 'bad' pass rates).
                * Films rated between **3 and 6** consistently outperform the global average, peaking at **70%** for the 3–4 bracket.
                """
            )

# ==========================================
# TAB 3: INDUSTRY & PRODUCTION
# ==========================================
with tab_industry:
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            st.subheader("By Director")
            st.image("images/influence_real.png", use_container_width=True)
            st.markdown(
                "💡 **Wes Craven** leads with a **100%** pass rate (13 films), followed by **Tim Burton (66.7%)** and **Woody Allen (62.5%)**, whereas **Joel Schumacher (16.7%)** and **Brian De Palma (28.6%)** sit at the bottom."
            )

    with col2:
        with st.container(border=True):
            st.subheader("By Production Company")
            st.image("images/influence_cie-prod.png", use_container_width=True)
            st.markdown(
                "💡 Independent and European studios like **Miramax (64.6%)** and **Canal+ (57.3%)** top the chart alongside **Walt Disney Pictures (57.1%)**, while legacy Hollywood studios like **United Artists (32.9%)** and **Warner Bros. (39.9%)** trail behind."
            )

    col3, col4 = st.columns(2)
    with col3:
        with st.container(border=True):
            st.subheader("By Country")
            st.image("images/influence_pays.png", use_container_width=True)
            st.markdown(
                "💡 **South Korea (90.9%)** and the **Netherlands (73.3%)** lead the ranking, while the **USA (50.6%, 2,920 films)** sits right on the global average."
            )

    with col4:
        with st.container(border=True):
            st.subheader("By Original Language")
            st.image("images/influence_langue.png", use_container_width=True)
            st.markdown(
                "💡 **Korean (90.0%)** and **French (62.7%)** productions outperform English-language films (**50.7%**), while **Italian (26.7%)** ranks lowest."
            )

    with st.container(border=True):
        st.subheader("Impact of Production Budget")
        st.image("images/influence_budget.png", use_container_width=True)
        st.markdown(
                """
                Budget size doesn't seem to have a clear effect on the pass rate :
                * Films between **$5M and $25M** perform best (**55.4%–57.4%**, which is the overall average pass rate).
                * Both micro-budget films (**< $1M: 43.0%**) and upper-mid blockbusters (**$50M–$100M: 41.7%**) fall significantly below average.
                * However, the information of budget size was missing in almost half of the dataset, so these conclusions may not be exact.
                """
            )

# ==========================================
# TAB 4: KEYWORDS & SEMANTICS
# ==========================================
with tab_nlp:
    with st.container(border=True):
        st.subheader("Analysis of main keywords describing the movie")
        st.image("images/words.png", use_container_width=True)
        col_pass, col_fail = st.columns(2)
        with col_pass:
            st.success(
                "**Passing Movies:** Dominated by interpersonal and family dynamics (*sister sister relationship*, *mother daughter relationship*, *marriage*, *high school*, *woman director*, *lgbt*)."
            )
        with col_fail:
            st.error(
                "**Failing Movies:** Heavily skewed toward combat, espionage, and male-centric tropes (*soldier*, *spy*, *sport*, *cia*, *war*, *assassin*, *film noir*)."
            )

    with st.container(border=True):
        st.subheader("Most discriminative words in synopsis")
        st.image("images/words-impact-test.png", use_container_width=True)
        st.markdown(
            """
            * Keywords tied to **female relationships** and **coming-of-age stories** strongly drive to a high pass rate, whereas **military and espionage** tags pull the rate down.
            * This analysis is quite similar from the previous one (made on the "key-words" given by the IMDb dataset), but also confirm that "stop-words" in sentences are very useful to discriminate passing/failing movies, while there are usually removed in NLP work.
            """
        )
