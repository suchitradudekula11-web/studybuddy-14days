
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Day 05 - Flashcard Generator
def make_flashcards(topic):

    llm = get_llm()

    card_maker = llm.with_structured_output(FlashcardSet)

    prompt = f"""
    Create exactly five beginner-friendly flashcards
    about {topic}.

    Each flashcard must contain a question and a
    one-line answer.
    """

    result = card_maker.invoke(prompt)

    return result


# Day 05 - Quiz Generator
def make_quiz(topic):

    llm = get_llm()

    quiz_maker = llm.with_structured_output(QuizSet)

    prompt = f"""
    Create exactly three beginner-friendly quiz questions
    about {topic}.

    Each question must contain exactly four options.

    correct_index must identify the correct option:
    0 = first option
    1 = second option
    2 = third option
    3 = fourth option
    """

    result = quiz_maker.invoke(prompt)

    return result
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm


def summarise_chain():
    prompt = ChatPromptTemplate.from_template(
        """
        You are StudyBuddy, a friendly AI study assistant.

        Summarise the following study notes in simple English.

        Include:
        1. A suitable heading.
        2. Important concepts.
        3. Key points.
        4. A short conclusion.

        Study Notes:
        {text}
        """
    )

    chain = prompt | get_llm() | StrOutputParser()

    return chain