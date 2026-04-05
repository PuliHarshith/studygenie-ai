from groq import Groq
import os
import json
import random
from dotenv import load_dotenv

load_dotenv()

def _client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

DIFFICULTY_INSTRUCTIONS = {
    "🟢 Easy": (
        "Generate straightforward questions that test basic recall and understanding. "
        "Questions should be simple and answers obvious from the text."
    ),
    "🟡 Medium": (
        "Generate a mix of recall and comprehension questions. "
        "Some questions should require reading between the lines or connecting ideas."
    ),
    "🔴 Hard": (
        "Generate challenging questions that test deep understanding, analysis, and application. "
        "Include questions that require inference, comparison, or evaluation. "
        "Avoid obvious answers — wrong options should be plausible."
    ),
}

def generate_quiz(text, difficulty="🟡 Medium"):
    seed_phrase = random.choice([
        "Focus on surprising or lesser-known facts.",
        "Focus on definitions and key terms.",
        "Focus on causes, effects, and relationships between ideas.",
        "Cover a wide range of topics from the text.",
        "Focus on practical applications and real-world relevance.",
        "Focus on comparisons and contrasts within the text.",
    ])

    difficulty_instruction = DIFFICULTY_INSTRUCTIONS.get(difficulty, DIFFICULTY_INSTRUCTIONS["🟡 Medium"])

    response = _client().chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a quiz generator. Return ONLY valid JSON. "
                    "No markdown, no explanation, just the raw JSON array. "
                    "Every time you generate a quiz, make it DIFFERENT — vary the questions, "
                    "options, and focus areas. Never repeat the same set of questions."
                )
            },
            {
                "role": "user",
                "content": f"""Generate 5 multiple choice questions from the text below.

Difficulty: {difficulty}
Instruction: {difficulty_instruction}
Variation hint: {seed_phrase}

IMPORTANT:
- Make this quiz UNIQUE and DIFFERENT from any previously generated quiz on this topic.
- Wrong options (distractors) must be plausible, not obviously wrong.
- Each question must have exactly one clearly correct answer.

Return a JSON array in EXACTLY this format (no extra text):
[
  {{
    "question": "Question text?",
    "options": {{"A": "...", "B": "...", "C": "...", "D": "..."}},
    "answer": "A"
  }}
]

Text:
{text[:2500]}"""
            }
        ],
        model="llama-3.1-8b-instant",
        temperature=0.95,
        seed=random.randint(1, 99999)
    )

    content = response.choices[0].message.content.strip()

    # Strip markdown code fences if the model wraps output in them
    if "```" in content:
        parts = content.split("```")
        for part in parts:
            part = part.strip()
            if part.startswith("json"):
                part = part[4:].strip()
            if part.startswith("["):
                content = part
                break

    return json.loads(content)