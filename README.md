---
title: StudyGenie AI
emoji: 🧠
colorFrom: indigo
colorTo: purple
sdk: streamlit
sdk_version: 1.56.0
app_file: app.py
pinned: false
license: mit
short_description: AI study tool — summaries, quizzes & Q&A from docs
---

# 🧠 StudyGenie AI

An AI-powered study assistant that processes PDFs and images to help you learn smarter.

## Features

- 📄 **Smart Summaries** — Get structured, student-friendly summaries of any document
- 📝 **Interactive Quizzes** — Auto-generated multiple choice quizzes with 3 difficulty levels
- 💬 **AI Q&A Chatbot** — Ask follow-up questions about your document with memory
- 📖 **Topic Explainer** — Explain any concept from the document in depth

## Setup

This app requires a **Groq API key** to function.

1. Get a free API key at [console.groq.com](https://console.groq.com)
2. In your Hugging Face Space settings, go to **Settings → Variables and Secrets**
3. Add a secret named `GROQ_API_KEY` with your key value

## Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [Groq](https://groq.com/) — LLM inference (Llama 3.1)
- [EasyOCR](https://github.com/JaidedAI/EasyOCR) — Image text extraction
- [pdfplumber](https://github.com/jsvine/pdfplumber) — PDF text extraction
