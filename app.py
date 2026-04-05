import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="StudyGenie AI", page_icon="🧠", layout="wide")

# ── API Key Setup ──────────────────────────────────────────────────────────────
# Priority: HF Secret (env var) → sidebar input
api_key = os.getenv("GROQ_API_KEY", "")

with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    if not api_key:
        user_key = st.text_input(
            "🔑 Groq API Key",
            type="password",
            placeholder="gsk_...",
            help="Get a free key at https://console.groq.com"
        )
        if user_key:
            os.environ["GROQ_API_KEY"] = user_key
            api_key = user_key
    else:
        st.success("✅ API key loaded from environment.")

    st.markdown("---")
    st.markdown("### 🧠 About")
    st.markdown(
        "StudyGenie AI turns your PDFs & images into summaries, "
        "quizzes, and a smart chatbot — powered by **Groq + Llama 3.1**."
    )
    st.markdown("[Get a free Groq API key](https://console.groq.com)", unsafe_allow_html=False)

if not api_key:
    st.warning("👈 Please enter your **Groq API key** in the sidebar to get started.")
    st.stop()

# Import AI modules AFTER the key is set so they pick it up from os.environ
from pdf_reader import extract_text_from_pdf
from ocr_reader import extract_text_from_image
from summarizer import summarize_text
from quiz_generator import generate_quiz
from qa_bot import ask_about_content
from explainer import explain_answer, explain_topic

st.title("🧠 StudyGenie AI")
st.caption("Upload a PDF or image — get summaries, quizzes, and instant answers.")

uploaded_file = st.file_uploader("📂 Upload PDF or Image", type=["pdf", "jpg", "png"])

if uploaded_file:
    # Save and extract
    with open("temp_file", "wb") as f:
        f.write(uploaded_file.read())

    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf("temp_file")
    else:
        text = extract_text_from_image("temp_file")

    st.session_state["text"] = text
    st.success(f"✅ File loaded: **{uploaded_file.name}**")

    tab1, tab2, tab3 = st.tabs(["📄 Summary", "📝 Interactive Quiz", "💬 Ask a Question"])

    # ─────────────────────────────────────────────────────
    # TAB 1 — Summary
    # ─────────────────────────────────────────────────────
    with tab1:
        with st.expander("📃 View Raw Extracted Text"):
            st.write(text[:1500])

        if st.button("✨ Generate Summary", key="summary_btn"):
            with st.spinner("Summarizing your document..."):
                st.session_state["summary"] = summarize_text(text)

        if "summary" in st.session_state:
            st.markdown(st.session_state["summary"])

        # ── Explain Topic ──────────────────────────────────
        st.markdown("---")
        st.subheader("📖 Explain a Topic")
        st.caption("Type any concept or term from the document and get a structured explanation.")
        topic_input = st.text_input(
            "🔍 Topic to explain:",
            placeholder="e.g. Machine Learning, Photosynthesis, World War II...",
            key="topic_input"
        )
        if st.button("📖 Explain Topic", key="explain_topic_btn"):
            if topic_input.strip():
                with st.spinner(f"Explaining '{topic_input}'..."):
                    explanation = explain_topic(topic_input, st.session_state.get("text", ""))
                    st.session_state["topic_explanation"] = explanation
            else:
                st.warning("Please enter a topic to explain.")

        if "topic_explanation" in st.session_state:
            st.markdown(st.session_state["topic_explanation"])

    # ─────────────────────────────────────────────────────
    # TAB 2 — Interactive Quiz
    # ─────────────────────────────────────────────────────
    with tab2:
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
            generate_clicked = st.button("🎲 Generate New Quiz", key="quiz_btn")

        if generate_clicked:
            with st.spinner(f"Creating your {difficulty} quiz..."):
                try:
                    st.session_state["quiz"] = generate_quiz(text, difficulty)
                    st.session_state["quiz_submitted"] = False
                    st.session_state["quiz_score"] = None
                    st.session_state["quiz_results"] = None
                    st.session_state["explanations"] = {}
                    # Clear any leftover radio answers from previous quiz
                    for i in range(10):
                        st.session_state.pop(f"radio_{i}", None)
                except Exception as e:
                    st.error(f"❌ Could not generate quiz. Try again. ({e})")

        if "quiz" in st.session_state and st.session_state["quiz"]:
            quiz = st.session_state["quiz"]

            # ── Quiz form (before submission) ──────────────
            if not st.session_state.get("quiz_submitted", False):
                st.info(f"📋 **{difficulty} Quiz** — {len(quiz)} questions. Select your answers then click **Submit Quiz**.")

                with st.form("quiz_form"):
                    user_answers = {}
                    for i, q in enumerate(quiz):
                        st.markdown(f"**Q{i+1}. {q['question']}**")
                        options = [f"{k}) {v}" for k, v in q["options"].items()]

                        # index=None = no default pre-selection (the actual fix!)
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

            # ── Results (after submission) ──────────────────
            else:
                score = st.session_state["quiz_score"]
                total = len(quiz)
                pct = score / total

                st.subheader("📊 Your Results")

                # Score banner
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

                # Detailed answer review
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

                        # 💡 Explain button for every question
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

    # ─────────────────────────────────────────────────────
    # TAB 3 — Ask a Question (conversational)
    # ─────────────────────────────────────────────────────
    with tab3:
        st.subheader("💬 Ask Anything About This Document")
        st.caption("Ask follow-up questions too — I remember what you've asked before!")

        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = []  # list of {role, content}

        # Show chat history (newest first)
        for item in st.session_state["chat_history"]:
            if item["role"] == "user":
                st.chat_message("user").markdown(item["content"])
            else:
                st.chat_message("assistant").markdown(item["content"])

        # Input at the bottom
        question = st.chat_input("Ask something about the document...")

        if question:
            # Show user message immediately
            st.chat_message("user").markdown(question)

            with st.spinner("Thinking..."):
                answer = ask_about_content(
                    st.session_state.get("text", ""),
                    question,
                    history=st.session_state["chat_history"]
                )

            st.chat_message("assistant").markdown(answer)

            # Save to history
            st.session_state["chat_history"].append({"role": "user", "content": question})
            st.session_state["chat_history"].append({"role": "assistant", "content": answer})

        if st.session_state["chat_history"]:
            if st.button("🗑 Clear Chat", key="clear_chat"):
                st.session_state["chat_history"] = []
                st.rerun()

else:
    st.info("👆 Upload a PDF or image to get started.")