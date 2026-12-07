import json
from html import escape
from textwrap import dedent
from datetime import datetime

import streamlit as st


def greyed_out_text(text: str) -> str:
    """Return text wrapped in a span with greyed-out styling."""
    return f'<span style="color:#777;font-size:0.9em">{escape(text)}</span>'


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

st.title("📚 Model History")
st.caption("DATA SCIENCE / MODEL DEVELOPMENT")
st.write(
    "Follow the models explored during our investigation, from a year-only baseline "
    "to models using richer movie and cast data."
)

# st.markdown(
#     dedent("""\
#     <style>
#     div[data-testid="stRadio"] {
#         width: 100%;
#     }
#     div[data-testid="stRadio"] div[role="radiogroup"] {
#         display: flex;
#         justify-content: center;
#         gap: 0.5rem;
#         width: 100%;
#     }
#     div[data-testid="stRadio"] div[role="radiogroup"] label {
#         border: 1px solid #A3223D;
#         border-radius: 999px;
#         padding: 0.35rem 1rem;
#         background: #FAF8F5;
#         color: #A3223D;
#         cursor: pointer;
#         font-family: 'Courier New', monospace;
#         font-weight: 700;
#     }
#     div[data-testid="stRadio"] div[role="radiogroup"] label > div:first-child {
#         display: none;
#     }
#     div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
#         background: #A3223D;
#         color: #FAF8F5;
#     }
#     </style>
#     """),
#     unsafe_allow_html=True,
# )

model_type = st.radio(
    "Model type",
    options=["Binary (does the bechdel test pass?)", "Multiclass (what is the bechdel test result? 0, 1, 2 or 3)"],
    index=0,
    horizontal=True,
    label_visibility="collapsed",
)

accuracy_key = "binary_accuracy" if model_type == "Binary (does the bechdel test pass?)" else "multiclass_accuracy"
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
                        <div style="display:flex;align-items:center;gap:0.45rem;">
                            <span style="display:inline-flex;align-items:center;justify-content:center;
                                flex:0 0 1.8rem;width:1.8rem;height:1.8rem;border-radius:50%;
                                background:#A3223D;color:#FAF8F5;font-weight:700;">
                                {model_number:02d}
                            </span>
                            <span style="font-family:'Courier New',monospace;font-size:1rem;
                                font-weight:700;line-height:1.2;">
                                {escape(model['name'])}
                            </span>
                        </div>
                        """),
                        unsafe_allow_html=True,
                    )
                with accuracy_column:
                    st.markdown(
                        dedent(f"""\
                        <div style="display:flex;justify-content:flex-end;">
                            <div style="display:inline-flex;flex-direction:column;align-items:center;
                                justify-content:center;max-width:100%;padding:0.25rem 0.4rem;
                                border:1px solid #A3223D;border-radius:999px;background:#F4EDDF;
                                color:#A3223D;text-align:center;line-height:1.15;">
                                <span style="font-family:'Courier New',monospace;font-size:0.52rem;
                                    text-transform:uppercase;">
                                    {escape(accuracy_label)}
                                </span>
                                <strong>{accuracy_value:.1f}%</strong>
                            </div>
                        </div>
                        """),
                        unsafe_allow_html=True,
                    )
                st.caption(f"{model['model_type']} · {model['date']}  \n{model['output_type']}")

                details = [f"**Input data:**", greyed_out_text(f"{model['input_data']}")]
                details.append(f"**Comments:**")
                details.append(greyed_out_text(model["comments"]))
                details.append(f"**Author:** {greyed_out_text(model.get('author', 'Not specified'))}")
                st.markdown("  \n".join(details), unsafe_allow_html=True)
