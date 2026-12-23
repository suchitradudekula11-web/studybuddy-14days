# Day 03 – Comparing LLM Models

## Objective
Compare a large Groq model, a small Groq model, and a local Ollama model using the same three prompts. Measure response time and evaluate answer quality.

## Models Used
1. Large Groq – `openai/gpt-oss-120b`
2. Small Groq – `openai/gpt-oss-20b`
3. Local Ollama – `llama3.2`

## Prompts
1. What is Generative AI? Explain in 3 simple lines.
2. What is Machine Learning? Give two real-life examples.
3. Explain what an AI agent is to a beginner.

## Model Comparison Results

| Prompt | Model | Response Time (seconds) | Quality Score (1–5) |
|---|---|---:|---:|
| 1 | Large Groq | [actual time] | [score] |
| 1 | Small Groq | [actual time] | [score] |
| 1 | Local Ollama | [actual time] | [score] |
| 2 | Large Groq | [actual time] | [score] |
| 2 | Small Groq | [actual time] | [score] |
| 2 | Local Ollama | [actual time] | [score] |
| 3 | Large Groq | [actual time] | [score] |
| 3 | Small Groq | [actual time] | [score] |
| 3 | Local Ollama | [actual time] | [score] |

## Quality Scoring
- 1 – Very poor
- 2 – Partially correct
- 3 – Average
- 4 – Good and clear
- 5 – Excellent, accurate and easy to understand

## Project Implementation
Updated `studybuddy/llm.py` to read `LLM_PROVIDER` from the `.env` file.

Supported providers:
- `groq`
- `ollama`

The application can now switch between cloud and local models without changing the rest of the StudyBuddy code.

## Selected Model
Selected model: [write your selected model]

Reason: [explain based on your actual speed and quality results]

## Conclusion
This experiment helped me understand the differences between cloud-based and locally running language models. I learned how to measure response time, evaluate answer quality, and switch LLM providers using environment variables.
