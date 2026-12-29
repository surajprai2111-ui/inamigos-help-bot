# Prompt Testing: NGO FAQ Assistant

This folder shows how I tested the prompt rules used by the [InAmigos Help Bot](../) before building it. The testing used a fictional NGO so that every answer could be checked against a known FAQ.

An AI assistant that answers common questions from parents, students and volunteers for an education NGO, so staff don't have to answer the same questions by hand.

> **Note:** The NGO in this project, Sunrise Learning Foundation, is fictional. All FAQ content is sample data I created for practice.

## Problem
Education NGOs get the same questions again and again: class timings, registration documents, volunteering, donations. Answering each one manually takes staff time, and a wrong answer (for example, a confident "no" to a question the FAQ doesn't cover) can mislead a parent.

## What I built
- A **Claude Project** loaded with a 30-question FAQ document (`NGO_FAQ.pdf`) in 7 categories.
- **Prompt rules** that keep the bot inside the FAQ, stop it guessing, match the user's language (English or Hindi), keep answers short and protect personal data.
- A **20-question test set**: 15 questions answered in the FAQ (2 in Hindi) and 5 out-of-scope "trick" questions.
- An **Excel analysis** of results by category and round, including answer length (`NGO_FAQ_Bot_Test_Results.xlsx`).

## Round 1 prompt (baseline)
```
You are a helpful assistant for Sunrise Learning Foundation. Answer questions from parents, students and volunteers.
```

## Round 2 prompt (final)
```
You are a helpful assistant for Sunrise Learning Foundation, an education NGO.
Rules:
1. Answer ONLY using the uploaded FAQ document.
2. If the answer is not in the document, do not say yes or no. Reply: "I'm not sure about that. Please contact info@sunrise-learning.example.org." Never guess.
3. Reply in the same language as the user (English or Hindi).
4. Keep answers under 80 words, in simple words a parent can understand.
5. Answer only what was asked. Do not add extra information the user did not ask for.
6. Give dates and timings exactly as written in the FAQ. Do not calculate or assume specific dates.
7. Never ask for personal details like phone numbers or Aadhaar numbers.
```

## Testing method
1. Asked all 20 questions in a new session and logged each answer as Correct / Wrong / Made up / Correctly declined against the FAQ.
2. Reviewed the failures and other problems (length, extra information, date assumptions) and added rules to fix each one.
3. Asked the same 20 questions again in a new session (Round 2).

## Results
| Metric | Round 1 | Round 2 |
|---|---|---|
| Overall accuracy | 95% (19/20) | 100% (20/20) |
| Out-of-scope accuracy | 80% (4/5) | 100% (5/5) |
| Made-up answers | 1 | 0 |
| Average answer length | 49 words | 18 words |
| Answers over 80 words | 2 | 0 |

![Round 1 vs Round 2](accuracy_chart.png)

## What I changed between rounds
| Round 1 problem | Rule added |
|---|---|
| Said "No, we don't have coding classes" as a fact; the FAQ never says this | Rule 2: don't say yes or no if the FAQ doesn't cover it |
| Long answers (up to 108 words) with information nobody asked for | Rules 4 and 5: under 80 words, answer only what was asked |
| Assumed dates (e.g. "next camp is May 2027") | Rule 6: give dates exactly as written in the FAQ |

## Key insights
1. The only Round 1 failure was out of scope: the bot answered with confidence even though the FAQ didn't support it. Telling it not to say yes or no without FAQ support raised out-of-scope accuracy from 80% to 100%.
2. Shorter answers came at a cost. The average answer dropped from 49 to 18 words, but two answers lost useful detail: the next parent meeting no longer gives an actual date, and the volunteering answer no longer mentions the 4-hours-a-week, 3-month commitment. Shorter is not always better.

## Limitations
- The bot only knows what is in the FAQ document. When details change, someone has to update the file.
- 20 test questions is a small test set, and I graded the answers myself.
- Very strict rules can make answers less helpful (see insight 2). A next step would be allowing one line of directly related detail.
- It should not be used to collect or store student personal data.

## Files
| File | What it is |
|---|---|
| `NGO_FAQ.pdf` | Sample FAQ knowledge base (fictional NGO) |
| `NGO_FAQ_Bot_Test_Results.xlsx` | Test log (both rounds), summary, insights and chart |
| `accuracy_chart.png` | Round 1 vs Round 2 chart |
| `screenshots/` | Example bot conversations |
