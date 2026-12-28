import time

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader
)

from studybuddy.llm import get_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Initialize LLM
llm = get_llm()

# Create summary chain
prompt = ChatPromptTemplate.from_template(
    """
    Summarise the following content in simple English.
    Include important concepts and key points.

    Content:
    {text}
    """
)

summary_chain = prompt | llm | StrOutputParser()


# Load PDF document
pdf_loader = PyPDFLoader("data/python_notes.pdf")
pdf_docs = pdf_loader.load()

print("\nPDF DOCUMENT COUNT:", len(pdf_docs))
print("PDF METADATA:", pdf_docs[0].metadata)


# Load web page
url = "https://docs.python.org/3/tutorial/"

web_loader = WebBaseLoader(url)
web_docs = web_loader.load()

print("\nWEB DOCUMENT COUNT:", len(web_docs))
print("WEB METADATA:", web_docs[0].metadata)


print("\nDocument loading completed!")
# Stuff summarisation for web page

print("\n===== STUFF SUMMARISATION =====")

start_time = time.perf_counter()

web_text = "\n".join(
    doc.page_content for doc in web_docs
)

stuff_summary = summary_chain.invoke({
    "text": web_text[:8000]
})

stuff_time = time.perf_counter() - start_time

print("\nWeb Page Summary:")
print(stuff_summary)

print("Stuff execution time:", round(stuff_time, 2), "seconds")
# Map-Reduce summarisation for PDF

print("\n===== MAP-REDUCE SUMMARISATION =====")

start_time = time.perf_counter()

# MAP: Summarise each PDF page separately
page_summaries = []

for page in pdf_docs:
    page_summary = summary_chain.invoke({
        "text": page.page_content[:6000]
    })

    page_summaries.append(page_summary)

# REDUCE: Combine individual page summaries
combined_text = "\n\n".join(page_summaries)

final_summary = summary_chain.invoke({
    "text": combined_text[:8000]
})

map_reduce_time = time.perf_counter() - start_time

print("\nFinal PDF Summary:")
print(final_summary)

print(
    "Map-Reduce execution time:",
    round(map_reduce_time, 2),
    "seconds"
)