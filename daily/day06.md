# Day 06 – Building Terminal Chat with Conversation History | StudyBuddy

## Objective

The objective of Day 06 was to build a terminal-based chatbot with conversation history using LangChain messages.

StudyBuddy maintains previous user messages and AI responses to provide context-aware answers.

## Tasks Completed

### 1. Created the Chat Module

Created `studybuddy/chat.py` and implemented:

- A reusable `chat(history, user_text)` function.
- Terminal-based conversation loop.
- User message handling using `HumanMessage`.
- AI response generation using `llm.invoke()`.
- Updated conversation history.

### 2. Implemented StudyBuddy's Personality

Created a system message defining StudyBuddy as:

- Friendly and supportive.
- Beginner-friendly.
- Encouraging towards learners.
- Able to explain concepts using simple examples.
- Designed to ask a check-your-understanding question after explanations.

### 3. Implemented Conversation History

Stored messages using LangChain message classes:

- `SystemMessage`
- `HumanMessage`
- AI responses

Every new request sends the existing conversation history to the LLM.

### 4. Implemented History Trimming

Created a `trim_history()` function.

Trimming rule:

- Always preserve the system message.
- Keep only the last four conversation messages.
- Remove older messages.

### 5. Tested Conversation Memory

#### Before Trimming

I told StudyBuddy my name and exam date.

Then I asked unrelated questions and asked it to recall my details.

**Observation:** StudyBuddy could remember my name and exam date because the complete conversation history was available.

#### After Trimming

I repeated the experiment with history trimming enabled.

The system preserved only the system message and the last four conversation messages.

**Observation:** Older messages were removed. StudyBuddy could no longer reliably recall my earlier name and exam date.

## Key Learnings

1. Learned how LangChain message classes work.
2. Understood how conversation history is maintained.
3. Learned how to send previous messages to an LLM.
4. Implemented a reusable chat function.
5. Understood the importance of history trimming.
6. Observed how removing old messages affects conversational memory.

## Conclusion

Successfully implemented a terminal-based StudyBuddy chatbot with conversation history and a history-trimming mechanism.

This task demonstrated that LLM applications need to maintain and send conversation history to provide contextual responses.
