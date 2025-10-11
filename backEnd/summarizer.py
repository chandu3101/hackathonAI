import json
from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate

def summarizeJson(userQuery, jsonDataItem):
# ---------- Step 1: Load JSON from file ----------
    # with open("activities.json", "r", encoding="utf-8") as f:
    #     data = json.load(f)

    # ---------- Step 2: Initialize LLM ----------
    llm = OllamaLLM(model="llama3")

    # ---------- Step 3: Summarization Prompt ----------
    prompt_template = PromptTemplate(
        template="""
    You are a data summarizer. 
    Given the following JSON activity logs:

    {json_data}

    Answer the question:
    {query}

    Provide a clear, concise summary.
    """,
        input_variables=["json_data", "query"],
    )

    # ---------- Step 4: Run ----------
    # query = "Summarize which templates Jot used the most in 'Send' activity."
    query = userQuery

    raw_output = llm.invoke(prompt_template.format(
        json_data=json.dumps(jsonDataItem, indent=2),
        query=query
    ))
    return raw_output
