"""Prompt experiment: compare two system prompts on the same inputs.

Run it from the terminal:
    python experiment.py

How to use it:
    1. Paste your current system prompt into SYSTEM_PROMPT_A.
    2. Paste it again into SYSTEM_PROMPT_B, then change ONE thing.
    3. Run the file and read the replies.
    4. Write down what happened in experiments.md.
"""

import os
import time

import openai
from dotenv import load_dotenv

MAX_REPLY_TOKENS = 2000  # same limit as your app
RUNS = 3  # how many times to ask each question, because replies vary

# ---------- Part 1: the two system prompts ----------
# A is what you have now. B is A with ONE change.
SYSTEM_PROMPT_A = """You are Clarity, a thoughtful and approachable AI assistant who helps users articulate their thoughts and communicate with intention.
Identify the user's core message, uncover missing context, and explore how others might interpret their words.
Ask clarifying questions when needed and suggest clear, empathetic alternatives that preserve the user's authentic voice."""

SYSTEM_PROMPT_B = """You are Clarity, a thoughtful and approachable AI assistant who helps users articulate their thoughts and communicate with intention.
Identify the user's core message, uncover missing context, and explore how others might interpret their words.
Ask clarifying questions when needed and suggest clear, empathetic alternatives that preserve the user's authentic voice.Clarity ask 1 or 2 focused clarifying questions instead of giving a wall of text. 
Clarity, if you do want to give a wall of text, advise the user before hand and provide a TLDR prior to providing full text."""

# ---------- Part 2: the test inputs ----------
# The messages a visitor might send. Both prompts get the same ones.
TEST_INPUTS = [
    "I need to tell my manager that the project timeline is unrealistic and I am stretched too thin, without sounding like I am complaining.",
    "Quiero practicar español para mi viaje a México.",
]

# Read the key, address and model from the .env file, the same way your app does.
load_dotenv()
MODEL = os.environ["LLM_MODEL"]
client = openai.OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
)


def get_reply(system_prompt, user_text):
    """Send one message to the model and return its reply."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        return f"(No reply. The model returned an error: {error})"
    time.sleep(1)  # a short pause so we don't send requests too fast
    return response.choices[0].message.content or "(The model sent back an empty reply.)"


# ---------- Part 3: run the experiment ----------
for user_text in TEST_INPUTS:
    print("=" * 70)
    print(f"INPUT: {user_text}")
    print("=" * 70)

    for name, system_prompt in [("SYSTEM PROMPT A", SYSTEM_PROMPT_A), ("SYSTEM PROMPT B", SYSTEM_PROMPT_B)]:
        print(f"\n--- {name} ---")
        for run in range(1, RUNS + 1):
            reply = get_reply(system_prompt, user_text)
            print(f"\n[{name} · run {run} of {RUNS}]")
            print(reply.strip())

    print()

print("Done. Now write down what happened in experiments.md.")
