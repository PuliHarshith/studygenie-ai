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
                    "You are a patient and encouraging tutor. "
                    "Explain quiz answers in a clear, student-friendly way. "
                    "Keep explanations concise (3-5 sentences max). "
                    "Reference the document content where possible."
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
{text[:2500]}

Please explain:
1. Why "{correct_answer}) {correct_text}" is the correct answer (cite the document if possible).
{"2. Why the student's choice was incorrect." if wrong_part else ""}

Keep it encouraging, clear, and educational."""
            }
        ],
        model="llama-3.1-8b-instant",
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
                    "You are an expert tutor. Explain topics in a clear, well-structured, "
                    "and student-friendly way using the provided document as your primary source. "
                    "Use analogies and examples to make concepts easier to grasp."
                )
            },
            {
                "role": "user",
                "content": f"""Please explain the following topic based on the document:

Topic: {topic}

Document Content:
{text[:3000]}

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
        model="llama-3.1-8b-instant",
        temperature=0.4
    )
    return response.choices[0].message.content
