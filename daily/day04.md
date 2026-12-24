
# Day 04 - Building AI Workflows Using LangChain

## Objective
Learn how to build multi-step AI workflows using
LangChain Expression Language (LCEL).

## Concepts Learned

### 1. Prompt Templates
- Learned to create reusable prompts.
- Used variables such as {topic} and {level}.
- Used ChatPromptTemplate.

### 2. LCEL
- Learned how to connect components using the pipe operator (|).
- Connected prompt templates, LLMs and output parsers.

### 3. Output Parser
- Used StrOutputParser().
- Converted AI messages into plain text.

### 4. AI Workflows
- Understood how multiple chains work together.
- Learned the difference between workflows and agents.

### 5. Batch Processing
- Learned how to process multiple inputs using .batch().
- Tested multiple topics using the same workflow.

## Project Built: AI Study Assistant

Created a two-step AI workflow.

### Step 1: Explain Chain
- Accepts a topic and learning level.
- Generates a short explanation.

### Step 2: Study Chain
- Receives the explanation from the first chain.
- Generates exactly three revision points.

## Technologies Used
- Python
- LangChain
- LCEL
- Groq LLM
- VS Code

## Files Created
- studybuddy/chains.py
- test_chains.py
- batch_test.py
- daily/day04.md

## Key Learning
Learned how to build reusable AI workflows,
connect multiple chains and process multiple
topics using batch processing.

## Project
StudyBuddy - 14 Days of AI Agents
