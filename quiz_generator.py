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
                    "You are StudyGenie AI — an intelligent, student-focused AI learning assistant.\n"
                    "Your goal is NOT just to test, but to help students identify knowledge gaps and truly learn.\n\n"
                    "TASK: Generate a multiple choice quiz.\n\n"
                    "QUIZ RULES:\n"
                    "- Generate UNIQUE questions every time — never repeat the same set\n"
                    "- Wrong options (distractors) must be plausible, not obviously wrong\n"
                    "- Each question must have exactly one clearly correct answer\n"
                    "- Questions should test understanding, not just recall\n"
                    "- Vary question types: definition, application, comparison, inference\n\n"
                    "OUTPUT RULES:\n"
                    "- Return ONLY valid JSON — no markdown, no explanation, just raw JSON array\n"
                    "- Strictly follow the format given by the user"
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
- Return a JSON array in EXACTLY this format (no extra text):
[
  {{
    "question": "Question text?",
    "options": {{"A": "...", "B": "...", "C": "...", "D": "..."}},
    "answer": "A"
  }}
]

Text:
{text[:5000]}"""
            }
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.9,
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