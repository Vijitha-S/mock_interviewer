import streamlit as st
import time
import os
from tasks import INTERVIEW_QUESTIONS

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DataSci Interviewer | AI Mock Interview",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

/* Root theme */
:root {
    --bg: #0a0d14;
    --surface: #111520;
    --surface2: #181d2e;
    --accent: #00e5ff;
    --accent2: #7c4dff;
    --success: #00e676;
    --warning: #ffab40;
    --text: #e8eaf6;
    --muted: #7986a3;
    --border: #1e2740;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: var(--surface) !important; }

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #0d1b2a 0%, #1a1040 50%, #0a1628 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 2rem 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -20%;
    width: 60%;
    height: 200%;
    background: radial-gradient(ellipse, rgba(0,229,255,0.06) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    display: inline-block;
    background: rgba(0,229,255,0.1);
    border: 1px solid rgba(0,229,255,0.3);
    color: var(--accent);
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 1rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.2rem;
    color: #fff;
    margin: 0 0 0.5rem;
    line-height: 1.1;
}
.hero h1 span { color: var(--accent); }
.hero p {
    color: var(--muted);
    font-size: 0.95rem;
    margin: 0;
    font-family: 'Space Mono', monospace;
}

/* Progress bar */
.progress-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
    gap: 1rem;
}
.progress-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: var(--muted);
    white-space: nowrap;
}
.progress-bar-outer {
    flex: 1;
    height: 6px;
    background: var(--border);
    border-radius: 3px;
    overflow: hidden;
}
.progress-bar-inner {
    height: 100%;
    background: linear-gradient(90deg, var(--accent2), var(--accent));
    border-radius: 3px;
    transition: width 0.5s ease;
}
.progress-pct {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: var(--accent);
    white-space: nowrap;
}

/* Question card */
.question-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.q-number {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    color: var(--accent);
    letter-spacing: 0.12em;
    margin-bottom: 0.6rem;
}
.q-text {
    font-size: 1.05rem;
    font-weight: 600;
    color: #fff;
    line-height: 1.5;
}

/* Feedback card */
.feedback-good {
    background: rgba(0,230,118,0.07);
    border: 1px solid rgba(0,230,118,0.25);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-top: 0.75rem;
}
.feedback-improve {
    background: rgba(255,171,64,0.07);
    border: 1px solid rgba(255,171,64,0.25);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-top: 0.75rem;
}
.feedback-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.12em;
    margin-bottom: 0.4rem;
}
.feedback-text {
    font-size: 0.9rem;
    color: var(--text);
    line-height: 1.55;
}

/* Score summary */
.score-card {
    background: linear-gradient(135deg, #0d1b35, #1a1040);
    border: 1px solid var(--accent2);
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    margin-top: 1rem;
}
.score-num {
    font-family: 'Syne', sans-serif;
    font-size: 3.5rem;
    font-weight: 800;
    color: var(--accent);
    line-height: 1;
}
.score-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    color: var(--muted);
    letter-spacing: 0.1em;
    margin-top: 0.25rem;
}

/* Statemet card */
.state-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin: 0.5rem 0;
    font-size: 0.88rem;
    color: var(--text);
}

/* Streamlit widget overrides */
.stTextArea textarea {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.88rem !important;
    resize: vertical !important;
}
.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(0,229,255,0.15) !important;
}
.stButton > button {
    background: linear-gradient(135deg, var(--accent2), var(--accent)) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 1.5rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.85 !important; }
.stButton > button[kind="secondary"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    color: var(--muted) !important;
}

label { color: var(--muted) !important; font-size: 0.8rem !important; }
</style>
""", unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "stage": "welcome",          # welcome | interviewing | complete
        "q_index": 0,
        "answers": [],
        "feedbacks": [],
        "current_feedback": None,
        "answer_submitted": False,
        "use_ai": True,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

TOTAL_Q = len(INTERVIEW_QUESTIONS)


# ── Helper: get feedback (AI or rule-based) ───────────────────────────────────
def get_feedback(question: str, answer: str, use_ai: bool) -> str:
    if not answer.strip():
        return "⚠️ No answer provided. Please type your response before submitting."

    if use_ai:
        try:
            from crew import get_answer_feedback
            q_idx = INTERVIEW_QUESTIONS.index(question)
            return get_answer_feedback(q_idx, answer)
        except Exception as e:
            pass  # Fall through to rule-based

    # Rule-based fallback
    word_count = len(answer.strip().split())
    answer_lower = answer.lower()

    feedback_map = {
        "overfitting": [
            "regularization", "dropout", "cross-validation", "pruning", "early stopping"
        ],
        "regression": ["continuous", "predict", "linear", "output", "value"],
        "classification": ["category", "class", "label", "discrete", "binary"],
        "cross-validation": ["fold", "k-fold", "train", "test", "split", "generalize"],
        "missing data": ["impute", "mean", "median", "drop", "fill", "null", "nan"],
        "bias": ["underfitting", "overfitting", "complexity", "tradeoff", "variance"],
        "variance": ["overfitting", "complex", "noise", "training"],
    }

    keyword_hits = 0
    for concept, keywords in feedback_map.items():
        if any(kw in answer_lower for kw in keywords):
            keyword_hits += 1

    if word_count < 20:
        return "Try to give more details about the concept. A strong answer should cover the definition, why it matters, and ideally an example."
    elif word_count >= 20 and keyword_hits == 0:
        return "That's a start, but can you provide an example? Using concrete scenarios helps demonstrate real understanding."
    elif word_count >= 40 and keyword_hits >= 1:
        return "Good explanation! You covered the key idea clearly. Consider mentioning edge cases or real-world applications to make your answer even stronger."
    else:
        return "Good explanation! You're on the right track — try to be a bit more specific about the technical details next time."


# ── Render: Welcome ───────────────────────────────────────────────────────────
if st.session_state.stage == "welcome":
    st.markdown("""
    <div class="hero">
        <div class="hero-badge">🤖 AI-POWERED · CREWAI</div>
        <h1>Data Scientist<br><span>Mock Interview</span></h1>
        <p>6 questions · real-time AI feedback · powered by CrewAI agents</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="state-card">📊 <b>Role:</b> Data Scientist</div>
        <div class="state-card">❓ <b>Questions:</b> 6 technical questions</div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="state-card">🤖 <b>Feedback:</b> AI-generated per answer</div>
        <div class="state-card">⏱️ <b>Duration:</b> ~10–15 minutes</div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    use_ai = st.toggle(
        "Use CrewAI for feedback (requires OPENAI_API_KEY)",
        value=False,
        help="Toggle off for rule-based feedback (no API key needed)"
    )
    st.session_state.use_ai = use_ai

    if use_ai:
        api_key = st.text_input(
            "OpenAI API Key (for CrewAI)",
            type="password",
            placeholder="sk-...",
            help="Your key is used locally and not stored."
        )
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚀  Start Interview", use_container_width=True):
        st.session_state.stage = "interviewing"
        st.session_state.q_index = 0
        st.session_state.answers = []
        st.session_state.feedbacks = []
        st.session_state.current_feedback = None
        st.session_state.answer_submitted = False
        st.rerun()


# ── Render: Interviewing ──────────────────────────────────────────────────────
elif st.session_state.stage == "interviewing":
    q_idx = st.session_state.q_index
    question = INTERVIEW_QUESTIONS[q_idx]
    progress = q_idx / TOTAL_Q
    progress_pct = int(progress * 100)

    # Progress bar
    st.markdown(f"""
    <div class="progress-wrap">
        <span class="progress-label">PROGRESS</span>
        <div class="progress-bar-outer">
            <div class="progress-bar-inner" style="width:{progress_pct}%"></div>
        </div>
        <span class="progress-pct">{q_idx}/{TOTAL_Q}</span>
    </div>
    """, unsafe_allow_html=True)

    # Question card
    st.markdown(f"""
    <div class="question-card">
        <div class="q-number">QUESTION {q_idx + 1} OF {TOTAL_Q}</div>
        <div class="q-text">{question}</div>
    </div>
    """, unsafe_allow_html=True)

    # Show previous feedback if answer was submitted
    if st.session_state.answer_submitted and st.session_state.current_feedback:
        fb = st.session_state.current_feedback
        is_positive = any(w in fb.lower() for w in ["good", "great", "excellent", "solid", "correct", "well"])
        css_class = "feedback-good" if is_positive else "feedback-improve"
        label_color = "#00e676" if is_positive else "#ffab40"
        label_text = "✅ FEEDBACK" if is_positive else "💡 FEEDBACK"

        st.markdown(f"""
        <div class="{css_class}">
            <div class="feedback-label" style="color:{label_color}">{label_text}</div>
            <div class="feedback-text">{fb}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_next, col_skip = st.columns([3, 1])
        with col_next:
            btn_label = "Next Question →" if q_idx < TOTAL_Q - 1 else "🏁 Finish Interview"
            if st.button(btn_label, use_container_width=True):
                st.session_state.q_index += 1
                st.session_state.current_feedback = None
                st.session_state.answer_submitted = False
                if st.session_state.q_index >= TOTAL_Q:
                    st.session_state.stage = "complete"
                st.rerun()

    else:
        # Answer input
        answer = st.text_area(
            "Your answer",
            placeholder="Type your answer here… Be thorough and use examples where possible.",
            height=160,
            key=f"answer_{q_idx}",
            label_visibility="collapsed",
        )

        col_sub, col_skip = st.columns([3, 1])
        with col_sub:
            if st.button("Submit Answer", use_container_width=True):
                if answer.strip():
                    with st.spinner("🤖 Evaluating your response…"):
                        feedback = get_feedback(question, answer, st.session_state.use_ai)
                    st.session_state.answers.append(answer)
                    st.session_state.feedbacks.append(feedback)
                    st.session_state.current_feedback = feedback
                    st.session_state.answer_submitted = True
                    st.rerun()
                else:
                    st.warning("Please write your answer before submitting.")
        with col_skip:
            if st.button("Skip", use_container_width=True):
                st.session_state.answers.append("")
                st.session_state.feedbacks.append("Question skipped.")
                st.session_state.q_index += 1
                st.session_state.current_feedback = None
                st.session_state.answer_submitted = False
                if st.session_state.q_index >= TOTAL_Q:
                    st.session_state.stage = "complete"
                st.rerun()

    # Sidebar: question list
    with st.sidebar:
        st.markdown("### 📋 Questions")
        for i, q in enumerate(INTERVIEW_QUESTIONS):
            if i < q_idx:
                status = "✅"
            elif i == q_idx:
                status = "▶️"
            else:
                status = "⬜"
            st.markdown(f"{status} **Q{i+1}** — {q[:45]}…" if len(q) > 45 else f"{status} **Q{i+1}** — {q}")


# ── Render: Complete ──────────────────────────────────────────────────────────
elif st.session_state.stage == "complete":
    answered = sum(1 for a in st.session_state.answers if a.strip())
    score_pct = int((answered / TOTAL_Q) * 100)

    st.markdown(f"""
    <div class="hero">
        <div class="hero-badge">✅ INTERVIEW COMPLETE</div>
        <h1>Well done,<br><span>Candidate!</span></h1>
        <p>You've completed the Data Scientist mock interview.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="score-card">
        <div class="score-num">{answered}/{TOTAL_Q}</div>
        <div class="score-label">QUESTIONS ANSWERED</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>### 📝 Interview Summary", unsafe_allow_html=False)

    for i, (q, a, fb) in enumerate(zip(
        INTERVIEW_QUESTIONS,
        st.session_state.answers,
        st.session_state.feedbacks
    )):
        with st.expander(f"Q{i+1}: {q[:60]}…" if len(q) > 60 else f"Q{i+1}: {q}"):
            st.markdown(f"**Your answer:** {a if a.strip() else '_Skipped_'}")
            st.markdown(f"**Feedback:** {fb}")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Restart Interview", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
