# Day 12 – Introduction to n8n and LLM Workflow

## Objective
Learn workflow automation using n8n and integrate an LLM with StudyBuddy.

## What I Learned
- Introduction to n8n workflow automation.
- Understanding triggers and nodes.
- Working with JSON data.
- Using expressions to access and transform data.
- Making API requests using the HTTP Request node.
- Integrating Groq Chat Model with an LLM workflow.
- Generating AI-powered educational explanations.

## Workflow Implementation

Created a StudyBuddy workflow using the following nodes:

1. **Manual Trigger:** Starts the workflow when Execute Workflow is clicked.
2. **HTTP Request:** Fetches Transformer (deep learning) information from Wikipedia.
3. **Edit Fields:** Extracts the title and article content.
4. **Basic LLM Chain:** Generates a beginner-friendly explanation using Groq.
5. **Final StudyBuddy Output:** Stores the generated AI response.

## Technologies Used
- n8n
- Groq API
- Wikipedia REST API
- Large Language Models (LLMs)
- JSON
- Workflow Automation

## Result
Successfully executed the StudyBuddy n8n workflow. The LLM generated a simple explanation of Transformers in deep learning.

## Conclusion
Learned how to connect APIs, process information, and integrate an LLM using n8n to automate AI-powered learning workflows for StudyBuddy.