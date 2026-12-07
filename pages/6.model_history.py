import json
from html import escape
from textwrap import dedent

import streamlit as st


def greyed_out_text(text: str) -> str:
    """Return text wrapped in a span with greyed-out styling."""
    return f'<span style="color:#777;font-size:0.9em">{escape(text)}</span>'


st.set_page_config(page_title="Model History - Bechdel Project", layout="wide")

# read json from data/model_history.json

with open("data/model_history.json", "r") as f:
    MODEL_HISTORY = json.load(f)

st.title("📚 Model History")
st.caption("DATA SCIENCE / MODEL DEVELOPMENT")
st.write(
    "Follow the models explored during our investigation, from a year-only baseline "
    "to models using richer movie and cast data."
)

for first_index in range(0, len(MODEL_HISTORY), 3):
    card_columns = st.columns(3, gap="small")
    for offset, (column, model) in enumerate(zip(card_columns, MODEL_HISTORY[first_index : first_index + 3])):
        with column:
            with st.container(border=True):
                model_number = first_index + offset + 1
                accuracy_index = next(
                    (index for index, (label, _) in enumerate(model["performance"]) if "accuracy" in label.casefold()),
                    None,
                )
                if accuracy_index is None:
                    accuracy_label, accuracy_value = "Accuracy", "Not recorded"
                    additional_metrics = model["performance"]
                else:
                    accuracy_label, accuracy_value = model["performance"][accuracy_index]
                    additional_metrics = [
                        metric for index, metric in enumerate(model["performance"]) if index != accuracy_index
                    ]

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
                # if additional_metrics:
                #     other_performance = " · ".join(f"{label}: **{value}**" for label, value in additional_metrics)
                #     details.append(f"**Other metrics:** {other_performance}")
                details.append(f"**Comments:**")
                details.append(greyed_out_text(model["comments"]))
                # details.append(f"**Author:** {greyed_out_text(model.get('author', 'Not specified'))}")
                st.markdown("  \n".join(details), unsafe_allow_html=True)
