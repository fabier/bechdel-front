import json
from html import escape
from textwrap import dedent
from datetime import datetime

import streamlit as st


def greyed_out_text(text: str) -> str:
    """Return text wrapped in a span with greyed-out styling."""
    return f'<span class="model-history-muted">{escape(text)}</span>'


def normalize_performance(performance):
    """Convert performance data to label/value pairs."""
    if isinstance(performance, dict):
        labels = {
            "multiclass_accuracy": "Multiclass Accuracy",
            "binary_accuracy": "Binary Accuracy",
            "accuracy": "Accuracy",
        }
        return [(labels.get(key, key.replace("_", " ").title()), value) for key, value in performance.items()]
    return performance


st.set_page_config(page_title="Model History - Bechdel Project", layout="wide")

# read json from data/model_history.json
with open("data/model_history.json", "r") as f:
    MODEL_HISTORY = json.load(f)

MODEL_HISTORY = sorted(
    MODEL_HISTORY,
    key=lambda model: datetime.fromisoformat(model["date"]),
)

# -------------------- CINEMA BANNER --------------------
with st.container(horizontal_alignment="center", key="colossus_banner"):
    st.markdown("""
        <style>
        .st-key-colossus_banner [data-testid="stCaptionContainer"] {
            text-align: center;
        }
        </style>
    """, unsafe_allow_html=True)

    st.image("images/colossus.jpg", width=650, alt="Colossus: The Forbin Project (1970)")
    st.caption("*Colossus: The Forbin Project* (1970) — Directed by Joseph Sargent  \nBechdel Test: Failed ✗ (0 out of 3 criteria met)")

with st.container(key="model_title"):
    st.markdown("""
        <style>
        .st-key-model_title h1 {
            padding-top: 0 !important;
            margin-top: 0 !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("Model Experiments")
st.write(
    "Follow the models explored during our investigation, from a year-only baseline "
    "to models using richer movie and cast data."
)

with st.container(horizontal=True, horizontal_alignment="center"):
    model_type = st.radio(
        "Model type",
        options=["Multiclass", "Binary"],
        index=0,
        horizontal=True,
        label_visibility="collapsed",
    )

accuracy_key = "binary_accuracy" if model_type == "Binary" else "multiclass_accuracy"
accuracy_label = "Accuracy"
FILTERED_MODELS = [
    model for model in MODEL_HISTORY if isinstance(model["performance"], dict) and accuracy_key in model["performance"]
]
FILTERED_MODELS.sort(
    key=lambda model: model["performance"][accuracy_key],
    reverse=True,
)

for first_index in range(0, len(FILTERED_MODELS), 3):
    card_columns = st.columns(3, gap="small")
    for offset, (column, model) in enumerate(zip(card_columns, FILTERED_MODELS[first_index : first_index + 3])):
        with column:
            with st.container(border=True):
                model_number = first_index + offset + 1
                accuracy_value = model["performance"][accuracy_key]

                title_column, accuracy_column = st.columns([4, 1.5], gap="small")
                with title_column:
                    st.markdown(
                        dedent(f"""\
                        <div class="model-history-title">
                            <span class="model-history-number">
                                {model_number:02d}
                            </span>
                            <span class="model-history-name">
                                {escape(model['name'])}
                            </span>
                        </div>
                        """),
                        unsafe_allow_html=True,
                    )
                with accuracy_column:
                    st.markdown(
                        dedent(f"""\
                        <div class="model-history-accuracy-wrap">
                            <div class="model-history-accuracy">
                                <span class="model-history-accuracy-label">
                                    {escape(accuracy_label)}
                                </span>
                                <strong>{accuracy_value:.1f}%</strong>
                            </div>
                        </div>
                        """),
                        unsafe_allow_html=True,
                    )

                details = [f"**Input data:**", greyed_out_text(f"{model['input_data']}")]
                details.append(f"**Comments:**")
                details.append(greyed_out_text(model["comments"]))
                st.markdown("  \n".join(details), unsafe_allow_html=True)
