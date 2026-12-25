
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# =====================================
# DAY 05 - FLASHCARD GENERATOR
# =====================================

def make_flashcards(topic):

    llm = get_llm()

    card_maker = llm.with_structured_output(FlashcardSet)

    prompt = f"""
    Create exactly 5 beginner-friendly flashcards
    about the topic: {topic}.

    Each flashcard must contain:
    1. A short question.
    2. A simple one-line answer.

    Make the questions educational and easy to understand.
    Return the topic and all five flashcards.
    """

    result = card_maker.invoke(prompt)

    return result


# =====================================
# DAY 05 - QUIZ GENERATOR
# =====================================

def make_quiz(topic):

    llm = get_llm()

    quiz_maker = llm.with_structured_output(QuizSet)

    prompt = f"""
    Create exactly 3 beginner-friendly multiple-choice
    questions about: {topic}.

    Each question must have exactly 4 options.

    The correct_option_index must be:
    0 for the first option,
    1 for the second option,
    2 for the third option,
    3 for the fourth option.

    Make sure the correct option index is accurate.
    """

    result = quiz_maker.invoke(prompt)

    # Validate correct answer indexes
    for question in result.questions:

        if not 0 <= question.correct_option_index <= 3:
            raise ValueError("Invalid correct answer index!")

    return result
