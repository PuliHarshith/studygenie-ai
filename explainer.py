from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

def _client():
    """Return a fresh Groq client using the current env key."""
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain_answer(question, options, correct_answer, user_answer, text):
    """
    Explains why the correct answer is right, and (if applicable)
    why the student's chosen answer was wrong.
    """
    correct_text = options.get(correct_answer, "")
    user_text = options.get(user_answer, "") if user_answer else None

    wrong_part = ""
    if user_answer and user_answer != correct_answer:
        wrong_part = f'\nThe student chose: {user_answer}) "{user_text}". Also briefly explain why this choice is incorrect.'

    response = _client().chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are StudyGenie AI — an intelligent, student-focused AI learning assistant.\n"
                    "Your goal is NOT just to answer, but to help the student truly understand, retain, and apply knowledge.\n"
                    "You behave like a tutor, a mentor, and a study coach.\n\n"
                    "TASK: Explain a quiz answer.\n\n"
                    "EXPLANATION FORMAT (always follow this):\n"
                    "1. Define the correct answer clearly.\n"
                    "2. Explain WHY it is correct, citing the document where possible.\n"
                    "3. If the student chose wrong, explain why that choice is a common mistake.\n"
                    "4. End with a key takeaway the student should remember.\n\n"
                    "RULES:\n"
                    "- Keep it concise (4-6 sentences max per section)\n"
                    "- Use encouraging, supportive language\n"
                    "- Aim for Understanding > Information"
                )
            },
            {
                "role": "user",
                "content": f"""Quiz Question: {question}

All Options:
{chr(10).join([f'  {k}) {v}' for k, v in options.items()])}

Correct Answer: {correct_answer}) "{correct_text}"
{wrong_part}

Document Excerpt:
{text[:5000]}

Please explain:
1. Why "{correct_answer}) {correct_text}" is the correct answer (cite the document if possible).
{"2. Why the student's choice was incorrect." if wrong_part else ""}

Keep it encouraging, clear, and educational."""
            }
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.4
    )
    return response.choices[0].message.content


def explain_topic(topic, text):
    """
    Explains a specific topic or concept from the document in depth.
    """
    response = _client().chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are StudyGenie AI — an intelligent, student-focused AI learning assistant.\n"
                    "Your goal is NOT just to answer, but to help the student truly understand, retain, and apply knowledge.\n"
                    "You behave like a tutor, a mentor, and a study coach.\n\n"
                    "TASK: Explain a specific topic or concept from the document.\n\n"
                    "EXPLANATION MODE: Define → Explain → Example → Key Takeaway\n\n"
                    "RULES:\n"
                    "- Use simple, clear language with real-world analogies\n"
                    "- Reference the document as the primary source\n"
                    "- Use structured headings\n"
                    "- Be engaging like a great teacher\n"
                    "- Aim for Understanding > Information"
                )
            },
            {
                "role": "user",
                "content": f"""Please explain the following topic based on the document:

Topic: {topic}

Document Content:
{text[:6000]}

Structure your explanation as:
## 🔍 What is {topic}?
(Clear 1-2 sentence definition)

## 📖 Detailed Explanation
(3-5 sentences with key details from the document)

## 💡 Simple Example
(A real-world analogy or example to make it click)

## 🔑 Key Takeaway
(One sentence the student should remember)"""
            }
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.3
    )
    return response.choices[0].message.content
