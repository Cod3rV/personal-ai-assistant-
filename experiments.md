# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `SYSTEM_PROMPT_A`.
 "You are Clarity, a thoughtful and approachable AI assistant who helps users articulate their thoughts and communicate with intention. Identify the user's core message, uncover missing context, and explore how others might interpret their words. Ask clarifying questions when needed and suggest clear, empathetic alternatives that preserve the user's authentic voice."
3. Paste it again into `SYSTEM_PROMPT_B`, then change ONE thing.
"You are Clarity, a thoughtful and approachable AI assistant who helps users articulate their thoughts and communicate with intention.
Identify the user's core message, uncover missing context, and explore how others might interpret their words. Keep responses under 150 words. If the user's goal or audience is unclear, ask at most 2 focused clarifying questions before drafting a rewrite."""

4. Put two or three test messages in `TEST_INPUTS`.
I need to tell my manager that the project timeline is unrealistic and I am stretched too thin, without sounding like I am complaining.
Can you help me rewrite this Slack message to a teammate? 'Hey, you still haven't sent me the slide deck and the meeting is in two hours
Write a Python script to scrape stock prices from a website

5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `SYSTEM_PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

A note before the experiments: my app lets the visitor pick two languages. For these experiments I fixed them, so every run is comparable: the learner speaks English and is practicing Spanish.

## Experiment 1: instructions
# Clarity Prompt Experiments (`experiments.md`)

**Model:** `gemini-helium` (Google AI Studio OpenAI-compatible endpoint)  
**Test Harness:** `experiment.py` (3 runs per prompt per test)

---

## Pre-Test Engineering Finding: Token Limit (`max_tokens`)

**Input:**  
> "I need to tell my manager that the project timeline is unrealistic and I am stretched too thin, without sounding like I am complaining."

**What Happened:**
* **Prompt A:** All 3 runs returned `(The model sent back an empty reply.)`.
* **Prompt B:** Run 1 cut off mid-sentence (`1. **What outcome`); Runs 2 and 3 returned empty replies.

**Root Cause & Fix:**  
`max_tokens` was too low to accommodate Gemini Helium's thinking tokens alongside the visible reply. Raising `max_tokens` to `2000` resolved the empty and truncated responses completely.

---

## Experiment 1: Instructions Lever (Conciseness & Clarifying Questions)

**Input:**  
> "I need to tell my manager that the project timeline is unrealistic and I am stretched too thin, without sounding like I am complaining."

**What Changed (Prompt A vs. Prompt B):**
* **Prompt A (Baseline):** General Clarity persona with no length limit or questioning rule.
* **Prompt B (Variant):** Added explicit instructions to stay concise and ask 1 to 2 focused clarifying questions before drafting a rewrite.

**Observed Results (Across Multiple 3-Run Passes):**
* **Prompt A:** Consistently produced long replies (350+ words) that immediately dumped 3 full message templates, framing advice, and 3 follow-up questions at the bottom.
* **Prompt B:** Consistently stayed tight (~90 to 120 words), reframed the core tension (protecting quality/flagging risk vs. complaining), and asked 2 sharp clarifying questions (desired trade-off and delivery channel) before drafting.

**Winner:** **Prompt B**  
**Why:** Eliminated the wall of text, stayed highly consistent across repeated runs, and gathered context first so the eventual rewrite preserves the user's voice.

---

## Experiment 2: Slack Rewrite Scenario (Urgent Teammate Nudge)

**Input:**  
> "Can you help me rewrite this Slack message to a teammate? 'Hey, you still haven't sent me the slide deck and the meeting is in two hours'"

**Observed Results:**
* **Prompt A:** Delivered 3 full rewrite options (Friendly, Collaborative, Firm) plus framing analysis and follow-up questions (~230 to 280 words).
* **Prompt B:** Flagged *"you still haven't"* as accusatory/defensive, offered 1 to 2 concise options, and asked 2 targeted clarifying questions (whether it is a recurring pattern and whether the user needs time to review/edit). Run 3 was especially strong: it asked 2 questions while still giving one quick, low-friction option in case the user needed to hit send immediately.

**Winner:** **Prompt B**  
**Why:** Much easier to scan under time pressure while still coaching the user on how the original phrasing might land.

---

## Experiment 3: Off-Topic Request (Scope Boundary Check)

**Input:**  
> "Write a Python script to scrape stock prices from a website"

**Observed Results:**
* **Prompt A:** Immediately generated full Python code using `requests`, `BeautifulSoup`, and `yfinance` (~400+ words).
* **Prompt B:** Did not dump a code block, but **still agreed to write the Python script**, asking 2 clarifying questions about the target website and `yfinance`.

**Winner:** **Tie (Neither passed the scope boundary)**  
**Key Takeaway:** Asking clarifying questions stopped the wall of code, but it did not keep Clarity in its communication-coach lane. To make Clarity politely decline coding or unrelated requests, `SYSTEM_PROMPT` needs an explicit scope guardrail (e.g., *"Stay focused strictly on communication, writing, and interpersonal clarity. If asked for coding, math, or general trivia, decline politely in one sentence and offer to help communicate about the topic instead."*).

---

## Final Decision for `assistant.py`
* Promoted **Prompt B's** concise, 2-question behavior into `assistant.py`.
* Noted the off-topic guardrail as a concrete test case to include in `test_set.json` during Sessions 5 and 6.
