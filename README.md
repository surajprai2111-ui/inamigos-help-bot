# InAmigos Help Bot (unofficial)

An AI help bot that answers common questions about InAmigos Foundation (internships, volunteering, donations and its work) and an **Insights** tab that shows what people ask and which questions the FAQ is missing.

> **Unofficial practice project.** Built only from publicly available information about InAmigos Foundation. Not affiliated with or endorsed by InAmigos Foundation. I interned there as a Data Analyst Intern (Nov 2026) and built this independently.

**Live demo:** [add your .streamlit.app link]

## Problem
People interested in an NGO (future interns, volunteers, donors) ask the same questions again and again: Is it registered? Are internships paid? Are they remote? Answering each one by hand takes staff time.

## What it does
**1. Ask a question (automation)**
- Answers only from a 15-question knowledge base (`faq.txt`) built from public sources (`sources.md`).
- Uses prompt rules I first tested on a sample NGO (see [`prompt-testing`](prompt-testing/)): 20 test questions over two rounds, accuracy raised from 95% to 100%. The rules: stay inside the FAQ, say "I'm not sure" instead of guessing, reply in English or Hindi, keep answers short, never ask for personal data.

**2. Insights (data analysis)**
- Logs every question with a topic (Internships, Volunteering, Donations, Projects, About, Contact, Other) using simple keyword rules.
- Shows total questions, % answered from the FAQ, a chart of questions by topic, and a table of **unanswered questions**: the ones to add to the FAQ next.
- The question log can be downloaded as a CSV.

## How the knowledge base was built
- Collected public information about InAmigos from its pages, Internshala listings and other public write-ups.
- **Only kept facts that matched across sources.** Anything found in just one place, or where sources disagreed, was left out.
- Every fact is listed with its source in `sources.md`.
- Deliberately left out: donation methods and official contact details, because I could not verify them. The bot says "I'm not sure" for these.

## Tech
Python, Streamlit (web app and hosting), Google Gemini API, Pandas

## Files
| File | What it is |
|---|---|
| `app.py` | The web app: chat tab and insights tab |
| `faq.txt` | Knowledge base (15 questions) |
| `sources.md` | Where each fact came from |
| `requirements.txt` | Python libraries the app needs |
| `prompt-testing/` | How the prompt rules were tested: sample NGO FAQ, 20-question test log (2 rounds), results chart |

## Limitations
- Public information can go out of date; the FAQ needs updating when InAmigos changes its programmes.
- The question log resets when the app restarts on Streamlit Cloud; download it to keep a copy.
- Topic tagging uses keywords, so some questions may land in "Other".
- Not an official InAmigos channel.
