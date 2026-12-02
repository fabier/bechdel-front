import streamlit as st


def fact_card(emoji: str, stat: str, title: str, text: str, kind: str) -> None:
    """Display one fun fact in a bordered box, like the criteria on the home page."""
    color = {"pass": "green", "fail": "red", "mixed": "orange"}[kind]
    with st.container(border=True):
        st.markdown(f"## :{color}[{stat}]")
        st.markdown(f"**{emoji} {title}**")
        st.markdown(text, unsafe_allow_html=True)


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
