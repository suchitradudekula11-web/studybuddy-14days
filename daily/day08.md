# Day 08 – Document Loaders & Summarisation

## Objective
To load PDF and text documents and generate AI-powered summaries using LangChain.

## What I Implemented

1. Created a data folder.
2. Added a Python text file.
3. Generated a Python notes PDF.
4. Installed document loader packages.
5. Created `studybuddy/loaders.py`.
6. Implemented the `load_all()` function.
7. Created a summarisation chain in `chains.py`.
8. Tested document loading.
9. Integrated the summarisation button into Streamlit.

## Technologies Used

- Python
- LangChain
- Streamlit
- PyPDF
- LangChain Community

## Files Created

- data/python_basics.txt
- data/python_notes.pdf
- studybuddy/loaders.py
- test_loaders.py
- test_summary.py

## Output

StudyBuddy successfully loaded the documents and generated
an AI-powered summary of Python programming basics.

## Conclusion

Successfully implemented document loading and AI-powered
summarisation in StudyBuddy. 
## Challenge Execution Results

### Document Loading
- PDF documents loaded: 1
- Web documents loaded: 1
- PDF metadata successfully displayed.
- Web page metadata successfully displayed.

### Stuff Summarisation
- Used WebBaseLoader to load the Python tutorial.
- Passed web page content to the LLM in one summarisation request.
- Execution time: 172.81 seconds.

### Map-Reduce Summarisation
- Used PyPDFLoader to load the Python PDF.
- Summarised individual PDF pages.
- Combined page summaries into a final summary.
- Execution time: 47.55 seconds.

### Stuff vs Map-Reduce Comparison

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Input | Web page | PDF |
| Processing | All content together | Separate sections |
| Execution time | 172.81 seconds | 47.55 seconds |
| Result | Web summary | PDF summary |

In this test, Map-Reduce completed faster.
However, the methods processed different documents,
so this is not a controlled speed comparison.

### Conclusion
Successfully implemented PDF loading, web page loading,
Stuff summarisation and Map-Reduce summarisation.