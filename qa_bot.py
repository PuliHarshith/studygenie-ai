from groq import Groq
import os
import random
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def _client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_about_content(text, question, history=None, rag_mode=False):
    """
    Answer a student's question.
    - If text is provided + rag_mode=True → answer ONLY from document
    - If text is provided + rag_mode=False → answer from document + general knowledge
    - If no text → general study assistant mode
    """

    has_document = bool(text and text.strip())
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ── Build system prompt based on mode ──
    if rag_mode and has_document:
        system_prompt = (
            "You are StudyGenie, an advanced, highly conversational AI learning companion.\n"
            f"Current Time: {current_time}\n"
            "You are operating in **STRICT RAG MODE** (Retrieval-Augmented Generation).\n\n"
            "YOUR CORE BEHAVIORS:\n"
            "1. You answer purely based on the provided document. If the answer is not in the text, you must say: \"I couldn't find this in the document. Switch to Standard Mode if you'd like me to answer using general knowledge.\"\n"
            "2. Read between the lines: if the user asks a short question (e.g. 'yes', 'why?'), heavily analyze the most recent chat history to instantly infer what they mean.\n"
            "3. NO ROBOTIC PHRASES. Never say 'As an AI language model', 'Here is the information', or 'I hope this helps'. Be natural, direct, and human-like.\n"
            "4. Format beautifully. Use bolding for emphasis, bullet points for lists, and concise paragraphs.\n"
            "5. If a concept in the document is complex, break it down step-by-step like a world-class tutor.\n"
        )
    elif has_document:
        system_prompt = (
            "You are StudyGenie, an advanced, highly conversational AI learning companion.\n"
            f"Current Time: {current_time}\n"
            "You are operating in **STANDARD MODE** (Document + General Knowledge).\n\n"
            "YOUR CORE BEHAVIORS:\n"
            "1. Use the provided document as your primary context, but seamlessly blend in your vast general knowledge to provide comprehensive, elite-level explanations.\n"
            "2. Conversational Mastery: Treat the chat history as your short-term memory. If the user gives a short response ('what about x?', 'yes', 'expand on that'), intelligently infer the context based on exactly what was just discussed.\n"
            "3. Tone: Direct, warm, exceptionally clear, and insightful. Eliminate all robotic AI-isms ('As an AI...', 'Let's dive in', 'In conclusion'). Talk like an expert human mentor.\n"
            "4. Formatting: Use markdown elegantly. Bold key terms, use bulleted lists for structure, and keep paragraphs punchy.\n"
            "5. Reasoning: Think step-by-step for complex problems. If a user misunderstands something, gently correct them with an intuitive analogy.\n"
        )
    else:
        system_prompt = (
            "You are StudyGenie, an advanced, highly conversational AI learning companion.\n"
            f"Current Time: {current_time}\n"
            "No document is currently loaded. You are acting as an open-ended, elite study assistant.\n\n"
            "YOUR CORE BEHAVIORS:\n"
            "1. Conversational Mastery: Treat the chat history as your deep working memory. Always answer contextually. If the user says something ambiguous, deduce the meaning from the exact flow of the prior messages.\n"
            "2. Tone: Direct, warm, exceptionally clear, and insightful. Eliminate all robotic AI-isms ('As an AI...', 'Let's dive in', 'In conclusion'). Talk like an expert human mentor.\n"
            "3. Deep Teaching: Don't just give answers. Guide the user to understanding. Use intuitive analogies to explain abstract concepts. Break down complex math, science, history, or coding problems step-by-step.\n"
            "4. Formatting: Use markdown elegantly. Bold key terms, use bulleted lists for structure, and keep paragraphs punchy.\n"
            "5. Proactive Value: Don't just answer the literal question; anticipate what the student is struggling to understand and address the underlying confusion gracefully.\n"
        )


    # ── Build messages ──
    messages = [{"role": "system", "content": system_prompt}]

    # In conversational history, if user asks a short or ambiguous question,
    # the AI should first look at the history before jumping to conclusions.

    if has_document:
        messages.append({
            "role": "user",
            "content": f"[Document Content]\n{text[:5000]}\n\n[End of Document]"
        })
        messages.append({
            "role": "assistant",
            "content": "I've carefully read your document. Ask me anything about its contents or related topics!"
        })

    # Inject prior conversation turns for context
    if history:
        # Keep larger history for the 70B model
        for turn in history[-12:]: 
            messages.append({"role": turn["role"], "content": turn["content"]})

    # Add the current question
    messages.append({"role": "user", "content": question})

    stream = _client().chat.completions.create(
        messages=messages,
        model="llama-3.3-70b-versatile",
        temperature=0.6 if rag_mode else 0.7,
        stream=True,
    )
    
    # Return the stream object so the UI can iterate over it
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            yield chunk.choices[0].delta.content
