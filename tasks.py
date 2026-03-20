from crewai import Task

# ── The 6 Data Scientist Role-Specific Interview Questions ─────────────────────
INTERVIEW_QUESTIONS = [
    "What is overfitting in machine learning, and what techniques would you use to prevent it?",
    "Explain the difference between regression and classification. Give a real-world example of each.",
    "What is the purpose of cross-validation, and how does k-fold cross-validation work?",
    "How would you handle missing data in a dataset before training a machine learning model?",
    "What is the bias-variance tradeoff, and how does it influence your choice of model complexity?",
    "Describe a data science project you have worked on. What model did you use and how did you evaluate its performance?",
]

# ── Hints for feedback agent (what a good answer should include) ───────────────
ANSWER_HINTS = [
    "regularization (L1/L2), dropout, early stopping, more training data, cross-validation",
    "regression predicts continuous values (e.g., house prices); classification predicts categories (e.g., spam/not spam)",
    "k-fold splits data into k subsets, trains on k-1, tests on 1, rotates — reduces evaluation variance",
    "imputation (mean/median/mode), deletion, model-based imputation, flagging missing as a feature",
    "bias = underfitting (high error on train+test); variance = overfitting (low train error, high test error); complex models reduce bias but increase variance",
    "any project is fine — key aspects: problem statement, data pipeline, model selection rationale, evaluation metrics (accuracy, F1, AUC, RMSE)",
]


def create_question_task(agent, question_index: int) -> Task:
    """Create a task for the question agent to present a specific question."""
    question = INTERVIEW_QUESTIONS[question_index]
    return Task(
        description=(
            f"You are conducting a Data Scientist technical interview. "
            f"Present the following question clearly and professionally to the candidate.\n\n"
            f"Question {question_index + 1} of {len(INTERVIEW_QUESTIONS)}: {question}\n\n"
            f"Only state the question — do not answer it, hint at the answer, or add commentary."
        ),
        expected_output=f"The interview question stated clearly: '{question}'",
        agent=agent,
    )


def create_feedback_task(agent, question: str, candidate_answer: str) -> Task:
    """Create a task for the feedback agent to evaluate a candidate's answer."""
    # Find index to get the hint
    try:
        idx = INTERVIEW_QUESTIONS.index(question)
        hint = ANSWER_HINTS[idx]
    except ValueError:
        hint = "technical accuracy and depth"

    return Task(
        description=(
            f"Evaluate this Data Scientist interview answer and provide feedback.\n\n"
            f"QUESTION: {question}\n\n"
            f"CANDIDATE'S ANSWER: {candidate_answer}\n\n"
            f"A strong answer should mention: {hint}\n\n"
            f"Instructions:\n"
            f"1. Write 2–3 sentences of constructive, encouraging feedback.\n"
            f"2. Acknowledge what the candidate got right.\n"
            f"3. Point out what could be improved or expanded.\n"
            f"4. End with exactly ONE of these closing phrases:\n"
            f"   - 'Good explanation!'\n"
            f"   - 'Try to give more details about the concept.'\n"
            f"   - 'That's correct, but can you provide an example?'\n"
            f"   - 'Great answer with solid technical depth!'\n"
            f"   - 'Consider mentioning [specific concept] next time.'\n"
            f"Do NOT use bullet points. Write in paragraph form only."
        ),
        expected_output="2–3 sentences of constructive feedback ending with one of the closing phrases.",
        agent=agent,
    )
