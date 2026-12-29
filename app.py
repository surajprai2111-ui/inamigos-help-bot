# InAmigos Help Bot (unofficial) - web app
# Tab 1 answers questions using Gemini (Google's AI model).
# Tab 2 analyses the questions people ask, so the FAQ can be improved.

import csv
import os
from datetime import datetime

import pandas as pd
import streamlit as st
from google import genai
from google.genai import types

# ---------- Settings ----------
# Copy the current "Flash" model name from Google AI Studio if this one stops working.
MODEL_NAME = "gemini-3.5-flash"
LOG_FILE = "questions_log.csv"
NOT_SURE = "I'm not sure about that."

# The same rules that scored 100% in Round 2 of testing, adapted for InAmigos.
RULES = f"""You are an unofficial help bot that answers questions about InAmigos Foundation, an Indian non-profit.
Rules:
1. Answer ONLY using the FAQ document below.
2. If the answer is not in the document, do not say yes or no. Reply exactly: "{NOT_SURE} Please check InAmigos Foundation's official pages or its Internshala listings." Never guess.
3. Reply in the same language as the user (English or Hindi).
4. Keep answers under 80 words, in simple words.
5. Answer only what was asked. Do not add extra information the user did not ask for.
6. Give dates, durations and amounts exactly as written in the FAQ.
7. Never ask for personal details like phone numbers or Aadhaar numbers."""

# Keywords used to sort each question into a topic. Simple rules = easy to explain and check.
CATEGORY_KEYWORDS = {
    "Internships": ["intern", "internship", "stipend", "apply", "certificate", "duration", "remote", "work from home"],
    "Volunteering": ["volunteer", "coordinator", "field"],
    "Donations": ["donat", "80g", "tax", "sponsor", "fund"],
    "Projects": ["project", "bachpanshala", "education", "food", "women", "environment", "animal", "skill"],
    "About InAmigos": ["founder", "founded", "who", "where", "based", "registered", "section 8", "what is"],
    "Contact": ["contact", "email", "phone", "website", "reach"],
}


def categorise(question):
    q = question.lower()
    for category, words in CATEGORY_KEYWORDS.items():
        if any(word in q for word in words):
            return category
    return "Other"


def log_question(question, answer):
    is_new = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["Time", "Question", "Category", "Answered"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            question,
            categorise(question),
            not answer.strip().startswith(NOT_SURE),
        ])


# ---------- Load the FAQ once ----------
@st.cache_data
def load_faq():
    with open("faq.txt", encoding="utf-8") as f:
        return f.read()


faq_text = load_faq()

# ---------- Connect to Gemini ----------
# The API key is stored in Streamlit "Secrets", never in this file or on GitHub.
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


def ask_bot(question):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=RULES + "\n\nFAQ DOCUMENT:\n" + faq_text,
            temperature=0.2,   # low = consistent answers, less guessing
        ),
    )
    return response.text


# ---------- Page layout ----------
st.set_page_config(page_title="InAmigos Help Bot (unofficial)", page_icon="🤝")
st.title("🤝 InAmigos Help Bot")
st.caption("Unofficial practice project. Answers come only from publicly available information about "
           "InAmigos Foundation. Not affiliated with or endorsed by InAmigos Foundation.")

ask_tab, insights_tab = st.tabs(["Ask a question", "Insights"])

# ----- Tab 1: chat -----
with ask_tab:
    st.write("Try: *Who founded InAmigos?*, *Are internships paid?*, *What is Project Bachpanshala?*, "
             "*Kya internship work from home hai?*")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    question = st.chat_input("Ask about InAmigos, internships, volunteering or donations...")
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        try:
            answer = ask_bot(question)
            log_question(question, answer)
        except Exception:
            answer = "Sorry, I can't answer right now. Please try again in a minute."
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()

# ----- Tab 2: insights -----
with insights_tab:
    st.subheader("What are people asking?")
    if not os.path.exists(LOG_FILE):
        st.info("No questions yet. Ask something in the first tab.")
    else:
        log = pd.read_csv(LOG_FILE)
        total = len(log)
        answered_pct = log["Answered"].mean() * 100

        col1, col2, col3 = st.columns(3)
        col1.metric("Questions asked", total)
        col2.metric("Answered from FAQ", f"{answered_pct:.0f}%")
        col3.metric("Not answered", int((~log["Answered"]).sum()))

        st.write("**Questions by topic**")
        st.bar_chart(log["Category"].value_counts())

        st.write("**Questions the bot could not answer** (candidates to add to the FAQ)")
        unanswered = log[~log["Answered"]][["Time", "Question", "Category"]]
        if unanswered.empty:
            st.write("None so far.")
        else:
            st.dataframe(unanswered, hide_index=True)

        st.download_button("Download question log (CSV)", log.to_csv(index=False),
                           file_name="questions_log.csv", mime="text/csv")
        st.caption("The log resets when the app restarts on Streamlit Cloud. Download it to keep a copy.")
