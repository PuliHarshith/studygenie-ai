from groq import Groq
import os
import random
from dotenv import load_dotenv

load_dotenv()

def _client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_about_content(text, question, history=None):
    """
    Answer a student's question about the document.
    `history` is a list of {"role": "user"|"assistant", "content": "..."} dicts
    for multi-turn conversation context.
    """

    persona_variants = [
        "You are an enthusiastic, friendly tutor who loves helping students understand difficult topics. Use analogies and real-world examples.",
        "You are a patient study coach. Break down complex ideas step by step and check for understanding.",
        "You are a sharp academic assistant. Give precise, well-structured answers with clear explanations.",
    ]

    system_prompt = (
        f"{random.choice(persona_variants)}\n\n"
        "Always base your answer on the provided document, but supplement with clear explanations "
        "if the document alone isn't enough. Tailor your response to what the student actually needs — "
        "if the question is basic, keep it simple; if it's deep, go deep. "
        "Never give the exact same phrasing as a previous response."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": f"[Document Content]\n{text[:3000]}\n\n[End of Document]"
        },
        {
            "role": "assistant",
            "content": "I've read the document. Ask me anything about it!"
        }
    ]

    # Inject prior conversation turns for context
    if history:
        for turn in history[-6:]:  # Keep last 6 turns to stay within token limits
            messages.append({"role": turn["role"], "content": turn["content"]})

    # Add the current question
    messages.append({"role": "user", "content": question})

    response = _client().chat.completions.create(
        messages=messages,
        model="llama-3.1-8b-instant",
        temperature=0.75,
    )
    return response.choices[0].message.content
