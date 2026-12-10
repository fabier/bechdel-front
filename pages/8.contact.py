import streamlit as st

st.set_page_config(page_title="Contact page", layout="wide")
st.title("Try the App!")

# Création de deux colonnes : gauche pour le QR code (1 part), droite pour les crédits (2 parts)
col_qr, col_credits = st.columns([1, 2], gap="large", vertical_alignment="center")

# -------------------- COLONNE GAUCHE : QR CODE & LINK --------------------
with col_qr:
    with st.container(horizontal_alignment="center"):
        st.image("images/qrcode.svg", width=280)
        st.markdown(
            "<p style=\"text-align: center; font-family: 'Courier New', monospace !important; "
            'color: #843449; letter-spacing: 1px; font-size: 0.9rem; margin-top: 0.5rem;">'
            '🔗 <a href="https://bechdel-project.streamlit.app" target="_blank" '
            'style="color: #843449; text-decoration: underline;">bechdel-project.streamlit.app</a></p>',
            unsafe_allow_html=True,
        )

# -------------------- COLONNE DROITE : PARCHMENT END CREDITS --------------------
with col_credits:
    team_members = [
        {
            "name": "Antoine Formantin",
            "role": "Data Script Doctor & Backend Producer",
            "linkedin": None,
        },
        {
            "name": "Audrey Vandomel",
            "role": "Set Designer (Frontend) & Data Analyst",
            "linkedin": "https://www.linkedin.com/in/vandomel-audrey/",
        },
        {
            "name": "Hélène Jacquelin",
            "role": "Art Director & Data Analyst",
            "linkedin": "https://www.linkedin.com/in/helene-jacquelin/",
        },
        {
            "name": "Julie Wurtz",
            "role": "Lead Casting & Predictive Modeling Director",
            "linkedin": "https://www.linkedin.com/in/julie-wurtz-206776132/",
        },
        {
            "name": "Pierre Fabier",
            "role": "Technical Producer — API & Architecture",
            "linkedin": "https://www.linkedin.com/in/pierrefabier/",
        },
    ]

    teachers_and_ta_line_1 = [
        "Adrien Krinitzky",
        "Arthur Sion",
        "Ben Auzanneau",
    ]
    teachers_and_ta_line_2 = [
        "Julie Hallez",
        "Pierre Tricotteaux",
        "Wisal Dhakouani",
    ]

    # On remplace l'espace entre le prénom et le nom par un espace insécable (&nbsp;)
    teachers_html_1 = " • ".join(
        f'<span style="white-space: nowrap !important; display: inline-block;">{name.replace(" ", "\u00A0")}</span>'
        for name in teachers_and_ta_line_1
    )
    teachers_html_2 = " • ".join(
        f'<span style="white-space: nowrap !important; display: inline-block;">{name.replace(" ", "\u00A0")}</span>'
        for name in teachers_and_ta_line_2
    )

    team_items = []
    for member in team_members:
        if member["linkedin"]:
            name_html = (
                f'<a href="{member["linkedin"]}" target="_blank" '
                f'style="color: inherit; text-decoration: underline; text-decoration-color: #843449;">'
                f'<strong>{member["name"]}</strong></a>'
            )
        else:
            name_html = f'<strong>{member["name"]}</strong>'

        team_items.append(
            f'<li>{name_html} — <span style="color: #555; font-style: italic;">{member["role"]}</span></li>'
        )

    team_html = "".join(team_items)
    teachers_html = teachers_html_1
    teachers_html += "<br>"
    teachers_html += teachers_html_2

    credits_html = (
        '<div style="width: 100%; padding: 1.8rem 2.2rem; '
        "background: radial-gradient(ellipse at center, #FAF5EA 20%, #F4EDDF 75%, #E3D4BC 100%); "
        "border: 1px solid rgba(132, 52, 73, 0.35); border-radius: 4px; "
        'box-shadow: inset 0 0 15px rgba(139, 110, 70, 0.12);">'
        "<div style=\"font-family: 'Courier New', monospace; font-size: 1.35rem; font-weight: 700; margin-bottom: 0.15rem;\">"
        "End Credits</div>"
        "<div style=\"font-family: 'Courier New', monospace; color: #843449; letter-spacing: 1px; font-size: 0.85rem; margin-bottom: 1.2rem;\">"
        "LE WAGON 🚂 BATCH #2377 PRODUCTION</div>"
        "<div style=\"font-family: 'Courier New', monospace; color: #843449; letter-spacing: 1px; font-size: 0.85rem; margin-bottom: 0.4rem;\">"
        "DIRECTED &amp; ENGINEERED BY</div>"
        f'<ul style="margin-top: 0; margin-bottom: 1.2rem; padding-left: 1.2rem; line-height: 1.7;">{team_html}</ul>'
        "<div style=\"font-family: 'Courier New', monospace; color: #843449; letter-spacing: 1px; font-size: 0.85rem; margin-bottom: 0.3rem;\">"
        "EXECUTIVE PRODUCERS</div>"
        f'<p style="margin-top: 0; margin-bottom: 1.2rem; font-size: 0.95rem;">{teachers_html}</p>'
        "<div style=\"font-family: 'Courier New', monospace; color: #843449; letter-spacing: 1px; font-size: 0.85rem; margin-bottom: 0.3rem;\">"
        "SPECIAL THANKS</div>"
        '<p style="margin-top: 0; margin-bottom: 1rem; font-size: 0.95rem;">'
        "Alison Bechdel — <em>Dykes to Watch Out For</em> (1985)</p>"
        "<div style=\"text-align: right; font-family: 'Courier New', monospace; color: #843449; font-weight: 700; letter-spacing: 1px; font-size: 0.9rem;\">"
        "FADE OUT.</div>"
        "</div>"
    )

    st.markdown(credits_html, unsafe_allow_html=True)
