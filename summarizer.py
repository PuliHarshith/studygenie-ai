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
                    "You are an expert educational summarizer. "
                    "Create highly structured, student-friendly summaries using markdown formatting."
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
{text[:3000]}"""
            }
        ],
        model="llama-3.1-8b-instant",
        temperature=0.3
    )
    return response.choices[0].message.content