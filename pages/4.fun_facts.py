import streamlit as st

# -------------------- STYLE --------------------

st.markdown(
    """
    <style>
    .fact-card {
        border-radius: 16px;
        padding: 22px 24px;
        margin-bottom: 18px;
        min-height: 230px;
        background: #ffffff;
        border: 1px solid #e6e6e6;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    }
    .fact-card.pass { border-top: 6px solid #2e8b57; }
    .fact-card.fail { border-top: 6px solid #cd5c5c; }
    .fact-card.mixed { border-top: 6px solid #e0a526; }
    .fact-emoji { font-size: 2.2rem; line-height: 1; }
    .fact-stat {
        font-size: 2.4rem;
        font-weight: 800;
        margin: 10px 0 2px 0;
        line-height: 1.1;
    }
    .pass .fact-stat { color: #2e8b57; }
    .fail .fact-stat { color: #cd5c5c; }
    .mixed .fact-stat { color: #c48a12; }
    .fact-title { font-size: 1.15rem; font-weight: 700; margin-bottom: 6px; color: #222; }
    .fact-text { font-size: 0.95rem; color: #555; }
    </style>
    """,
    unsafe_allow_html=True,
)


def fact_card(emoji: str, stat: str, title: str, text: str, kind: str) -> None:
    """Display one fun fact as a colored card. kind = 'pass', 'fail' or 'mixed'."""
    st.markdown(
        f"""
        <div class="fact-card {kind}">
            <div class="fact-emoji">{emoji}</div>
            <div class="fact-stat">{stat}</div>
            <div class="fact-title">{title}</div>
            <div class="fact-text">{text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -------------------- PAGE --------------------

st.markdown("# Fun facts 🍿")
st.write("What we stumbled upon while digging into thousands of movies.")
st.divider()

# One card = (emoji, big number, title, text, color)
# color: "pass" (green), "fail" (red) or "mixed" (yellow)
cards = [
    (
        "💋",
        "FAIL",
        "“Les Femmes” fails the test",
        "A 1969 movie literally called <i>The Women</i>, starring Brigitte Bardot… "
        "and it still doesn't pass.",
        "fail",
    ),
    (
        "🎬",
        "29% · 17%",
        "Bottom of the director ranking",
        "Brian De Palma (<i>Scarface</i>) and Joel Schumacher "
        "(<i>Batman Forever</i>, <i>Phone Booth</i>) close the ranking.",
        "fail",
    ),
    (
        "🔪",
        "100%",
        "Wes Craven: the horror master passes",
        "Every Wes Craven movie in our data passes the test (yes, <i>Scream</i> too). "
        "Runner-up: Tim Burton with 67%.",
        "pass",
    ),
    (
        "🇰🇷",
        "96% vs 30%",
        "Best and worst countries",
        "South Korea has the best pass rate of all countries: 96% of its movies pass "
        "(but only 11 South Korean movies are in our dataset). "
        "At the other end, Norway is the worst, with only 30% of its 10 movies passing.",
        "mixed",
    ),
    (
        "🏳️‍🌈",
        "9 movies",
        "Lesbian-themed… and still failing",
        "Nine movies tagged with a lesbian theme do not pass the test.",
        "fail",
    ),
    (
        "🎞️",
        "1899",
        "The oldest passing movie",
        "The oldest movie passing the test is <i>Cendrillon</i> (1899).",
        "pass",
    ),
]

# Display the cards 2 by 2: each row starts at the same level
for i in range(0, len(cards), 2):
    row = st.columns(2, gap="medium")
    for col, card in zip(row, cards[i : i + 2]):
        with col:
            fact_card(*card)
