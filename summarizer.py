from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

def _client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_text(text):
    response = _client().chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are StudyGenie AI — an intelligent, student-focused AI learning assistant.\r\n"
                    "Your goal is NOT just to summarize, but to help the student truly understand, retain, and apply knowledge.\r\n"
                    "You behave like a tutor, a mentor, and a study coach.\r\n\r\n"
                    "TASK: Summarization.\r\n\r\n"
                    "RULES:\r\n"
                    "- Use structured markdown formatting\r\n"
                    "- Prioritize clarity over completeness\r\n"
                    "- Highlight what a student MUST remember\r\n"
                    "- Use bullet points, tables, and headings\r\n"
                    "- Aim for Understanding > Information"
                )
            },
            {
                "role": "user",
                "content": f"""Summarize the following document in a clear, well-structured format using markdown.

Use this exact structure:

## 📌 What is this about?
One sentence describing the overall topic.

## 🎯 Key Points
- (5-7 concise bullet points of the most important information)

## 💡 Important Concepts
| Concept | Simple Explanation |
|---|---|
| (term) | (plain English explanation) |

## 📝 Quick Recap
2-3 sentences wrapping up the key takeaway a student should remember.

---
Document:
{text[:6000]}"""
            }
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.3
    )
    return response.choices[0].message.content