import os
import streamlit as st
from groq import Groq

MODEL = "openai/gpt-oss-120b"


def client():
    # Never put a visitor's key in os.environ: that is shared by every visitor.
    return Groq(api_key=st.session_state.get("groq_key") or os.getenv("GROQ_API_KEY"))
