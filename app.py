"""Streamlit web page for Code Review Buddy.

Put this file in the main project folder (next to pyproject.toml), then run:
    python -m streamlit run app.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import streamlit as st

from review_buddy.cli import load_model, review_code
from review_buddy.paths import artifact_path

st.set_page_config(page_title="Code Review Buddy", page_icon="🧑‍🏫", layout="centered")

SAMPLES = {
    "(write your own)": "",
    "Missing colon": "def greet(name)\n    print('Hello', name)\n",
    "CamelCase names": (
        "def GetTotalPrice(itemList):\n"
        "    finalTotal = 0\n"
        "    for eachItem in itemList:\n"
        "        finalTotal += eachItem\n"
        "    return finalTotal\n"
    ),
    "Shared default list": (
        "def remember_word(word, found=[]):\n"
        "    found.append(word)\n"
        "    return found\n"
    ),
    "String built in a loop": (
        "def glue_words(words):\n"
        "    sentence = ''\n"
        "    for word in words:\n"
        "        sentence += word\n"
        "    return sentence\n"
    ),
    "Deep nesting": (
        "def check(user):\n"
        "    if user:\n"
        "        if user.active:\n"
        "            if user.age >= 18:\n"
        "                if user.country == 'IN':\n"
        "                    if user.verified:\n"
        "                        return 'ok'\n"
        "    return 'no'\n"
    ),
    "Clean code": (
        "def average(scores):\n"
        "    if not scores:\n"
        "        return 0\n"
        "    total = 0\n"
        "    for score in scores:\n"
        "        total += score\n"
        "    return total / len(scores)\n"
    ),
}


@st.cache_resource(show_spinner="Loading the model...")
def get_model():
    """Load the saved model. If it is missing, train it once first."""
    if not artifact_path().exists():
        from review_buddy.train import run_experiment

        run_experiment(save=True)
    return load_model()


st.title("Code Review Buddy")
st.write(
    "Paste a short beginner Python snippet. The tool names the most likely "
    "type of issue and explains it in plain language."
)

choice = st.selectbox("Try an example or write your own", list(SAMPLES.keys()))
code = st.text_area(
    "Your Python code",
    value=SAMPLES[choice],
    height=260,
    key=f"code_{choice}",
    placeholder="def my_function(x):\n    return x",
)

if st.button("Review my code", type="primary"):
    if not code.strip():
        st.warning("Please paste some Python code first.")
    else:
        result = review_code(code, model=get_model())

        st.subheader(result["heading"])
        st.markdown(f"**Category:** `{result['label']}`")
        st.progress(
            min(max(result["score"], 0.0), 1.0),
            text=f"Model score: {result['score']:.0%}",
        )
        st.write(result["meaning"])

        if result["syntax_hint"]:
            st.error(result["syntax_hint"])

        st.markdown("**What to try next**")
        for number, step in enumerate(result["next"], start=1):
            st.markdown(f"{number}. {step}")

        with st.expander("Other categories the model considered"):
            for label, score in result["alternatives"]:
                st.write(f"{label}: {score:.0%}")

with st.expander("About and limits"):
    st.markdown(
        "- It names the **type** of problem. It does not point to the exact line "
        "or fix your code.\n"
        "- It gives **one category per snippet**, even if there are several issues.\n"
        "- It was trained on **synthetic (made-up) snippets**, so it can be wrong "
        "on real code, especially for logic and efficiency issues.\n"
        "- The model score is not a calibrated confidence. Treat this as a "
        "learning aid, not a grader."
    )
