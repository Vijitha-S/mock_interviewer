from crewai import Crew, Process
from agents import question_agent, feedback_agent
from tasks import create_question_task, create_feedback_task, INTERVIEW_QUESTIONS


def get_interview_question(question_index: int) -> str:
    """Use CrewAI to present a question for the given index."""
    task = create_question_task(question_agent, question_index)
    crew = Crew(
        agents=[question_agent],
        tasks=[task],
        process=Process.sequential,
        verbose=False,
    )
    result = crew.kickoff()
    return str(result)


def get_answer_feedback(question_index: int, candidate_answer: str) -> str:
    """Use CrewAI to generate feedback on a candidate's answer."""
    question = INTERVIEW_QUESTIONS[question_index]
    task = create_feedback_task(feedback_agent, question, candidate_answer)
    crew = Crew(
        agents=[feedback_agent],
        tasks=[task],
        process=Process.sequential,
        verbose=False,
    )
    result = crew.kickoff()
    return str(result)


def get_total_questions() -> int:
    """Return the total number of interview questions."""
    return len(INTERVIEW_QUESTIONS)


def get_raw_question(index: int) -> str:
    """Return the raw question text without agent processing."""
    return INTERVIEW_QUESTIONS[index]
