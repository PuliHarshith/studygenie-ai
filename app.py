import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="StudyGenie AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════════════════
#  CUSTOM CSS — CRED App Inspired Premium Brutalism
# ═══════════════════════════════════════════════════════════════
st.markdown("""
<style>
/* ── Import Google Font: Outfit (Geometry, High Premium) ── */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;800;900&display=swap');

/* ── Global Overrides ── */
html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
    background-color: #000000 !important;
    color: #F5F5F5 !important;
}

/* Base App Backgrounds to Pitch Black */
.stApp {
    background-color: #000000;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background-color: #060606 !important;
    border-right: 1px solid #222222;
}

section[data-testid="stSidebar"] .stMarkdown h2 {
    color: #FFFFFF;
    font-weight: 900;
    letter-spacing: -1px;
    font-size: 1.8rem;
}

/* ── Typography & Metallic Gradients ── */
.hero-title {
    font-size: 3.5rem;
    font-weight: 900;
    letter-spacing: -2px;
    background: linear-gradient(135deg, #F9D423 0%, #FF4E50 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
    line-height: 1;
    text-transform: uppercase;
}

.hero-subtitle {
    color: #888888;
    font-size: 1.1rem;
    font-weight: 400;
    margin-top: 8px;
    letter-spacing: 0px;
}

/* ── Premium Cards (CRED Neumorphism) ── */
.glass-card {
    background: #0A0A0A;
    border: 1px solid #222222;
    border-radius: 12px;
    padding: 32px;
    margin-bottom: 24px;
    box-shadow: 10px 10px 30px #000000, -5px -5px 20px rgba(30,30,30,0.5);
    transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}
.glass-card:hover {
    border-color: #FF4E50;
    transform: translateY(-2px);
}

/* ── Buttons (Chunky & Satisfying) ── */
.stButton > button {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 800 !important;
    font-size: 1rem !important;
    text-transform: uppercase !important;
    padding: 12px 24px !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    background-color: #FF4E50 !important;
    color: #FFFFFF !important;
    transform: scale(1.02);
    box-shadow: 0px 8px 20px rgba(255, 78, 80, 0.4);
}

/* ── Mode Badges & Feature Pills ── */
.mode-badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 4px;
    font-size: 0.70rem;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.mode-rag {
    background: #000000;
    color: #FF4E50;
    border: 1px solid #FF4E50;
}
.mode-standard {
    background: #000000;
    color: #F9D423;
    border: 1px solid #F9D423;
}

.feature-row {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin: 20px 0 30px;
}
.feature-pill {
    background: #0A0A0A;
    border: 1px solid #333333;
    border-radius: 6px;
    padding: 8px 18px;
    font-size: 0.85rem;
    font-weight: 600;
    color: #BBBBBB;
    white-space: nowrap;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* ── Tab Styling (Architectural) ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: transparent;
    border-bottom: 2px solid #222222;
    padding: 0;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border: none;
    padding: 16px 24px;
    font-weight: 700;
    font-size: 1.1rem;
    text-transform: uppercase;
    color: #666666;
    letter-spacing: 1px;
}
.stTabs [aria-selected="true"] {
    color: #FFFFFF !important;
    border-bottom: 3px solid #FF4E50 !important;
    background: transparent !important;
}

/* ── Chat Messages ── */
[data-testid="stChatMessage"] {
    background: #0A0A0A;
    border: 1px solid #222222;
    border-radius: 0px 16px 16px 16px;
    padding: 20px;
    margin-bottom: 16px;
    font-size: 1.05rem;
    line-height: 1.6;
}
[data-testid="stChatMessage"]:nth-child(even) {
    border-radius: 16px 0px 16px 16px;
    border-color: #333333;
}

/* ── Inputs / Text Boxes ── */
.stTextInput input, .stChatInputContainer textarea {
    background-color: #0A0A0A !important;
    color: #FFFFFF !important;
    border: 1px solid #333333 !important;
    border-radius: 8px !important;
    font-family: 'Outfit', sans-serif;
    font-size: 1rem;
}
.stTextInput input:focus, .stChatInputContainer:focus-within {
    border-color: #F9D423 !important;
    box-shadow: none !important;
}

/* ── Status Indicator ── */
.status-dot {
    display: inline-block;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    margin-right: 8px;
}
.status-online { background: #FF4E50; box-shadow: 0 0 8px #FF4E50; }
.status-offline { background: #555555; }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  API KEY SETUP
# ═══════════════════════════════════════════════════════════════
api_key = os.getenv("GROQ_API_KEY", "")

with st.sidebar:
    st.markdown('<h2>🧠 StudyGenie AI</h2>', unsafe_allow_html=True)
    st.caption("Your all-in-one AI study companion")

    st.markdown("---")

    # ── API Key ──
    if not api_key:
        st.markdown("### 🔑 API Key")
        user_key = st.text_input(
            "Groq API Key",
            type="password",
            placeholder="gsk_...",
            help="Get a free key at https://console.groq.com",
            label_visibility="collapsed"
        )
        if user_key:
            os.environ["GROQ_API_KEY"] = user_key
            api_key = user_key
    else:
        st.markdown(
            '<span class="status-dot status-online"></span> API Connected',
            unsafe_allow_html=True
        )

    st.markdown("---")

    # ── File Upload ──
    st.markdown("### 📂 Document")
    uploaded_file = st.file_uploader(
        "Upload PDF or Image",
        type=["pdf", "jpg", "png"],
        label_visibility="collapsed",
        help="Supports PDF, JPG, PNG"
    )

    st.markdown("---")

    # ── Mode Toggle ──
    st.markdown("### ⚡ Chat Mode")
    rag_mode = st.toggle(
        "🔒 RAG Mode (document-only)",
        value=False,
        help="ON = answers only from your document. OFF = uses document + general knowledge."
    )

    if rag_mode:
        st.markdown('<span class="mode-badge mode-rag">📄 RAG MODE</span>', unsafe_allow_html=True)
        st.caption("Answers strictly from your document")
    else:
        st.markdown('<span class="mode-badge mode-standard">🌐 STANDARD MODE</span>', unsafe_allow_html=True)
        st.caption("Uses document + general AI knowledge")

    st.markdown("---")
    st.markdown("### 💬 Chat Management")
    if st.button("➕ New Chat", use_container_width=True, help="Clears current chat history and starts fresh"):
        st.session_state["chat_history"] = []
        st.session_state.pop("summary", None)
        st.session_state.pop("quiz", None)
        st.session_state.pop("topic_explanation", None)
        st.rerun()

    st.markdown("---")
    st.markdown(
        '<p style="color: #64748b; font-size: 0.75rem; text-align: center;">'
        'Powered by Groq + Llama 3.1<br>Built with ❤️ by StudyGenie</p>',
        unsafe_allow_html=True
    )

# ── Stop if no API key ──
if not api_key:
    st.markdown('<p class="hero-title">🧠 StudyGenie AI</p>', unsafe_allow_html=True)
    st.warning("👈 Enter your **Groq API key** in the sidebar to get started.")
    st.markdown("[Get a free Groq API key →](https://console.groq.com)")
    st.stop()

# ── Import AI modules AFTER key is set ──
from pdf_reader import extract_text_from_pdf
from ocr_reader import extract_text_from_image
from summarizer import summarize_text
from quiz_generator import generate_quiz
from qa_bot import ask_about_content
from explainer import explain_answer, explain_topic

# ═══════════════════════════════════════════════════════════════
#  DOCUMENT PROCESSING
# ═══════════════════════════════════════════════════════════════
if uploaded_file:
    # Check if a new file is uploaded
    if "doc_name" not in st.session_state or st.session_state["doc_name"] != uploaded_file.name:
        with open("temp_file", "wb") as f:
            f.write(uploaded_file.read())

        if uploaded_file.type == "application/pdf":
            text = extract_text_from_pdf("temp_file")
        else:
            text = extract_text_from_image("temp_file")

        st.session_state["text"] = text
        st.session_state["doc_name"] = uploaded_file.name
        # Clear chat when new document is uploaded
        st.session_state["chat_history"] = []
        st.rerun()

# ═══════════════════════════════════════════════════════════════
#  INITIALIZE STATE
# ═══════════════════════════════════════════════════════════════
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# ═══════════════════════════════════════════════════════════════
#  HEADER
# ═══════════════════════════════════════════════════════════════
st.markdown('<p class="hero-title">🧠 StudyGenie AI</p>', unsafe_allow_html=True)

has_doc = "text" in st.session_state and st.session_state["text"]

if has_doc:
    doc_name = st.session_state.get("doc_name", "Document")
    st.markdown(
        f'<p class="hero-subtitle">📄 <strong>{doc_name}</strong> loaded • '
        f'{"🔒 RAG Mode" if rag_mode else "🌐 Standard Mode"}</p>',
        unsafe_allow_html=True
    )
else:
    st.markdown(
        '<p class="hero-subtitle">Your all-in-one AI study companion — upload a doc or just start chatting</p>',
        unsafe_allow_html=True
    )

# Feature pills
st.markdown("""
<div class="feature-row">
    <span class="feature-pill">💬 Smart Chat</span>
    <span class="feature-pill">📄 Summaries</span>
    <span class="feature-pill">📝 Quizzes</span>
    <span class="feature-pill">📖 Explain Topics</span>
    <span class="feature-pill">🔒 RAG Mode</span>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  TABS
# ═══════════════════════════════════════════════════════════════
if has_doc:
    tab_chat, tab_summary, tab_quiz, tab_explain = st.tabs([
        "💬 Chat", "📄 Summary", "📝 Quiz", "📖 Explain"
    ])
else:
    tab_chat = st.container()
    tab_summary = None
    tab_quiz = None
    tab_explain = None

# ═══════════════════════════════════════════════════════════════
#  TAB: 💬 CHAT (Always available)
# ═══════════════════════════════════════════════════════════════
with tab_chat:
    if not has_doc and not rag_mode:
        st.info("💡 **No document uploaded** — I'll use general knowledge. Upload a file in the sidebar for document-specific answers!")
    elif not has_doc and rag_mode:
        st.warning("🔒 **RAG Mode is ON** but no document is uploaded. Upload a document or switch to Standard Mode.")

    # Show chat history (in a container for better flow)
    chat_container = st.container()
    with chat_container:
        for item in st.session_state["chat_history"]:
            with st.chat_message(item["role"], avatar="🧠" if item["role"] == "assistant" else None):
                st.markdown(item["content"])

    # Chat input at the very bottom
    can_chat = not (rag_mode and not has_doc)

    if can_chat:
        if question := st.chat_input("Ask me anything — study topics, homework, concepts..."):
            # Append user message immediately
            st.session_state["chat_history"].append({"role": "user", "content": question})
            with chat_container:
                st.chat_message("user").markdown(question)

            # Get AI response
            with st.chat_message("assistant", avatar="🧠"):
                doc_text = st.session_state.get("text", "")
                
                # We don't need a spinner if we are streaming the answer immediately
                answer_stream = ask_about_content(
                    doc_text,
                    question,
                    history=st.session_state["chat_history"][:-1], # pass history excluding the new message
                    rag_mode=rag_mode
                )
                
                # Stream the text onto the UI in real-time
                full_answer = st.write_stream(answer_stream)
            
            # Save AI message and rerun for UI consistency
            st.session_state["chat_history"].append({"role": "assistant", "content": full_answer})
            st.rerun()
    else:
        st.caption("🔒 Please upload a document to enable RAG-only chatting.")


# ═══════════════════════════════════════════════════════════════
#  TAB: 📄 SUMMARY
# ═══════════════════════════════════════════════════════════════
if tab_summary is not None:
    with tab_summary:
        with st.expander("📃 View Raw Extracted Text", expanded=False):
            st.code(st.session_state["text"][:2000], language=None)

        if st.button("✨ Generate Summary", key="summary_btn", use_container_width=True):
            with st.spinner("Summarizing your document..."):
                st.session_state["summary"] = summarize_text(st.session_state["text"])

        if "summary" in st.session_state:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown(st.session_state["summary"])
            st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  TAB: 📝 QUIZ
# ═══════════════════════════════════════════════════════════════
if tab_quiz is not None:
    with tab_quiz:
        text = st.session_state["text"]

        col1, col2 = st.columns([1, 2])
        with col1:
            difficulty = st.selectbox(
                "🎯 Difficulty Level",
                ["🟢 Easy", "🟡 Medium", "🔴 Hard"],
                index=1,
                key="difficulty"
            )
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            generate_clicked = st.button("🎲 Generate New Quiz", key="quiz_btn", use_container_width=True)

        if generate_clicked:
            with st.spinner(f"Creating your {difficulty} quiz..."):
                try:
                    st.session_state["quiz"] = generate_quiz(text, difficulty)
                    st.session_state["quiz_submitted"] = False
                    st.session_state["quiz_score"] = None
                    st.session_state["quiz_results"] = None
                    st.session_state["explanations"] = {}
                    for i in range(10):
                        st.session_state.pop(f"radio_{i}", None)
                except Exception as e:
                    st.error(f"❌ Could not generate quiz. Try again. ({e})")

        if "quiz" in st.session_state and st.session_state["quiz"]:
            quiz = st.session_state["quiz"]

            # ── Quiz form (before submission) ──
            if not st.session_state.get("quiz_submitted", False):
                st.info(f"📋 **{difficulty} Quiz** — {len(quiz)} questions. Select your answers then click **Submit Quiz**.")

                with st.form("quiz_form"):
                    user_answers = {}
                    for i, q in enumerate(quiz):
                        st.markdown(f"**Q{i+1}. {q['question']}**")
                        options = [f"{k}) {v}" for k, v in q["options"].items()]
                        user_answers[i] = st.radio(
                            label=f"q{i}",
                            options=options,
                            index=None,
                            key=f"radio_{i}",
                            label_visibility="collapsed"
                        )
                        st.markdown("---")

                    submitted = st.form_submit_button("🎯 Submit Quiz", use_container_width=True)

                    if submitted:
                        score = 0
                        results = []
                        unanswered = 0

                        for i, q in enumerate(quiz):
                            raw = user_answers.get(i)
                            if raw is None:
                                unanswered += 1
                                selected = ""
                            else:
                                selected = raw.split(")")[0].strip()

                            correct = q["answer"]
                            is_correct = selected == correct
                            if is_correct:
                                score += 1

                            results.append({
                                "question": q["question"],
                                "user": selected,
                                "correct": correct,
                                "is_correct": is_correct,
                                "options": q["options"],
                                "unanswered": raw is None
                            })

                        if unanswered > 0:
                            st.warning(f"⚠️ You skipped {unanswered} question(s). They are marked as wrong.")

                        st.session_state["quiz_submitted"] = True
                        st.session_state["quiz_score"] = score
                        st.session_state["quiz_results"] = results
                        st.rerun()

            # ── Results (after submission) ──
            else:
                score = st.session_state["quiz_score"]
                total = len(quiz)
                pct = score / total

                st.subheader("📊 Your Results")

                if pct == 1.0:
                    st.success(f"🏆 **Perfect Score! {score}/{total}** — Outstanding!")
                elif pct >= 0.8:
                    st.success(f"🌟 **Great job! {score}/{total}** — You really know this material!")
                elif pct >= 0.6:
                    st.info(f"👍 **Good effort! {score}/{total}** — A bit more review and you'll ace it.")
                elif pct >= 0.4:
                    st.warning(f"📚 **Keep going! {score}/{total}** — Review the key points and try again.")
                else:
                    st.error(f"😅 **{score}/{total}** — Don't worry! Review the summary and retake the quiz.")

                st.progress(pct)

                st.markdown("### 📋 Answer Review")
                for i, r in enumerate(st.session_state["quiz_results"]):
                    if r["unanswered"]:
                        icon = "⬜"
                        status = "*(skipped)*"
                    elif r["is_correct"]:
                        icon = "✅"
                        status = ""
                    else:
                        icon = "❌"
                        status = ""

                    with st.container():
                        st.markdown(f"**{icon} Q{i+1}. {r['question']}** {status}")

                        if r["unanswered"]:
                            st.markdown("- You didn't answer this.")
                            correct_opt = r["options"].get(r["correct"], "—")
                            st.markdown(f"- ✅ Correct answer: **{r['correct']}) {correct_opt}**")
                        elif r["is_correct"]:
                            user_opt = r["options"].get(r["user"], "—")
                            st.markdown(f"- ✅ Your answer: **{r['user']}) {user_opt}**")
                        else:
                            user_opt = r["options"].get(r["user"], "—")
                            correct_opt = r["options"].get(r["correct"], "—")
                            st.markdown(f"- ❌ Your answer: ~~{r['user']}) {user_opt}~~")
                            st.markdown(f"- ✅ Correct answer: **{r['correct']}) {correct_opt}**")

                        if st.button(f"💡 Explain Q{i+1}", key=f"explain_q_{i}"):
                            with st.spinner("Generating explanation..."):
                                exp = explain_answer(
                                    question=r["question"],
                                    options=r["options"],
                                    correct_answer=r["correct"],
                                    user_answer=r["user"] if not r["unanswered"] else None,
                                    text=st.session_state.get("text", "")
                                )
                                if "explanations" not in st.session_state:
                                    st.session_state["explanations"] = {}
                                st.session_state["explanations"][i] = exp

                        if "explanations" in st.session_state and i in st.session_state["explanations"]:
                            with st.expander("📘 Explanation", expanded=True):
                                st.markdown(st.session_state["explanations"][i])

                        st.markdown("---")

                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("🔄 Retake Same Quiz", use_container_width=True):
                        st.session_state["quiz_submitted"] = False
                        st.session_state["quiz_score"] = None
                        st.session_state["quiz_results"] = None
                        for i in range(10):
                            st.session_state.pop(f"radio_{i}", None)
                        st.rerun()
                with col_b:
                    if st.button("🎲 Generate New Quiz", key="new_quiz_btn", use_container_width=True):
                        with st.spinner("Generating a fresh quiz..."):
                            try:
                                st.session_state["quiz"] = generate_quiz(
                                    text, st.session_state.get("difficulty", "🟡 Medium")
                                )
                                st.session_state["quiz_submitted"] = False
                                st.session_state["quiz_score"] = None
                                st.session_state["quiz_results"] = None
                                st.session_state["explanations"] = {}
                                for i in range(10):
                                    st.session_state.pop(f"radio_{i}", None)
                            except Exception as e:
                                st.error(f"❌ {e}")
                        st.rerun()

# ═══════════════════════════════════════════════════════════════
#  TAB: 📖 EXPLAIN
# ═══════════════════════════════════════════════════════════════
if tab_explain is not None:
    with tab_explain:
        st.subheader("📖 Explain a Topic")
        st.caption("Type any concept from your document — get a structured explanation.")

        topic_input = st.text_input(
            "🔍 Topic to explain:",
            placeholder="e.g. Machine Learning, Photosynthesis, World War II...",
            key="topic_input"
        )
        if st.button("📖 Explain Topic", key="explain_topic_btn", use_container_width=True):
            if topic_input.strip():
                with st.spinner(f"Explaining '{topic_input}'..."):
                    explanation = explain_topic(topic_input, st.session_state.get("text", ""))
                    st.session_state["topic_explanation"] = explanation
            else:
                st.warning("Please enter a topic to explain.")

        if "topic_explanation" in st.session_state:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown(st.session_state["topic_explanation"])
            st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  NO DOCUMENT — Show welcome state below chat
# ═══════════════════════════════════════════════════════════════
if not has_doc:
    st.markdown("---")
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <h3 style="color: #a78bfa;">📂 Upload a document to unlock all features</h3>
        <p style="color: #94a3b8;">
            Upload a PDF or image in the sidebar to enable:<br>
            <strong>📄 Smart Summaries</strong> • <strong>📝 Interactive Quizzes</strong> • 
            <strong>📖 Topic Explainer</strong> • <strong>🔒 RAG Mode</strong>
        </p>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 12px;">
            💬 Or just start chatting! I can help with any study topic.
        </p>
    </div>
    """, unsafe_allow_html=True)