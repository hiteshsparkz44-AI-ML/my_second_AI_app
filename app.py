import os

import streamlit as st
from groq import Groq

# ---- Easy-to-edit settings ----
APP_TITLE = "Text Helper"
MODEL = "openai/gpt-oss-20b"
# --------------------------------

# The instructions for each task
TASKS = {
    "Summarize": "Summarize the following text in a few short sentences.",
    "Translate": "Translate the following text into Hindi. Give only the translation.",
    "Write": "Write a short, polite email based on the following text.",
}

st.set_page_config(page_title=APP_TITLE)
st.title(APP_TITLE)

task = st.selectbox("What do you want to do?", list(TASKS.keys()))
text = st.text_area("Type or paste your text here:", height=200)

if st.button("Go"):
    # Read the secret key from the environment (never from this file)
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error(
            "The GROQ_API_KEY setting is missing. "
            "Please add your Groq key in Render's Environment settings and try again."
        )
    elif not text.strip():
        st.warning("Please type some text first.")
    else:
        try:
            client = Groq(api_key=api_key)
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant."},
                        {"role": "user", "content": f"{TASKS[task]}\n\n{text}"},
                    ],
                )
            answer = response.choices[0].message.content
            st.subheader("Answer")
            st.write(answer)
        except Exception:
            st.error("Sorry, the AI could not answer right now. Please try again in a moment.")
