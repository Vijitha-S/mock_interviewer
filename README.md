# 🧠 AI Mock Interviewer — Data Scientist Role
### Powered by CrewAI + Streamlit

A role-specific AI mock interviewer that simulates a real Data Scientist technical interview. Built with **CrewAI multi-agent framework** and a **Streamlit** UI.

---

## 🎯 Chosen Role: Data Scientist

This interviewer is customized for the **Data Scientist** role, covering:
- Machine Learning concepts (overfitting, bias-variance tradeoff)
- Model evaluation (cross-validation, metrics)
- Data preprocessing (handling missing data)
- Algorithm types (regression vs classification)
- Project-based discussion

---

## 🤖 CrewAI Agents

### 1. `question_agent` — Question Generator
- **Role:** Question Generator  
- **Goal:** Ask 5–6 role-specific Data Scientist interview questions  
- **Backstory:** 10+ years hiring DS at top tech companies (Google, Meta, Netflix)

### 2. `feedback_agent` — Interview Feedback Specialist
- **Role:** Interview Feedback Specialist  
- **Goal:** Provide constructive, encouraging 2–3 sentence feedback per answer  
- **Backstory:** Expert interview coach with thousands of DS interviews reviewed

---

## ❓ Interview Questions (6 Total)

1. What is overfitting in machine learning, and what techniques would you use to prevent it?
2. Explain the difference between regression and classification. Give a real-world example of each.
3. What is the purpose of cross-validation, and how does k-fold cross-validation work?
4. How would you handle missing data in a dataset before training a machine learning model?
5. What is the bias-variance tradeoff, and how does it influence your choice of model complexity?
6. Describe a data science project you have worked on. What model did you use and how did you evaluate its performance?

---

## 💬 Feedback Examples

After each answer, the AI gives feedback such as:
- *"Good explanation! You covered regularization techniques clearly — consider also mentioning early stopping next time."*
- *"Try to give more details about the concept. A strong answer should include both the definition and a concrete example."*
- *"That's correct, but can you provide an example? Linking it to a real dataset would strengthen your response."*

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. (Optional) Set your OpenAI API key for CrewAI feedback
```bash
export OPENAI_API_KEY=sk-...
```

### 3. Launch the Streamlit app
```bash
streamlit run app.py
```

### 4. Open in browser
Visit `http://localhost:8501`

---

## 📁 Project Structure

```
mock_interviewer/
├── app.py            # Streamlit UI — welcome, interview, results screens
├── agents.py         # CrewAI Agent definitions (question + feedback agents)
├── tasks.py          # Task definitions + 6 interview questions + answer hints
├── crew.py           # Crew orchestration — kickoff functions
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## ⚙️ Feedback Modes

| Mode | Description |
|------|-------------|
| **AI Mode** (Toggle ON) | Uses CrewAI's feedback_agent with OpenAI — personalized, context-aware feedback |
| **Rule-Based Mode** (Toggle OFF) | Uses keyword matching + word count heuristics — no API key needed |

---

## 📦 Requirements

```
streamlit>=1.32.0
crewai>=0.28.0
openai>=1.0.0
```

---

## 🎓 Assignment Notes

- **Step 1 — Role chosen:** Data Scientist  
- **Step 2 — Question Agent updated:** 6 role-specific technical questions  
- **Step 3 — Feedback added:** AI agent + rule-based fallback per answer  
- **Step 4 — Streamlit tested:** Welcome → Interview → Summary flow  
