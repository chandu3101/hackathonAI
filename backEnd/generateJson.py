import json
from langchain_ollama import OllamaLLM
from pydantic import BaseModel, Field
from langchain.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from localApiCall import callLocalApi

def generateJsonFn(promptQuestion) :

# Step 1: Define schema
    class ActivityRequest(BaseModel) :
        userName: str = Field(..., description="The name of the user")
        templateType: str | None = Field(None, description="The type of template, e.g. Image, PDF (optional)")
        activityType: str = Field(..., description="The activity performed, e.g. downloaded, uploaded")

    # Step 2: Prompt template (STRICT JSON output)
    prompt = PromptTemplate(
        template="""You are an information extractor. 
        Return ONLY a valid JSON object in this format:
        {{
        "userName": "...",
        "templateType": "...",
        "activityType": "..."
        }}

        Do not add any explanation, notes, or markdown. 
        Just output JSON.

        User query: {query}
        """,
            input_variables=["query"],
        )

    # Step 3: Initialize Ollama
    llm = OllamaLLM(model="llama3")

    # Step 4: Build FAISS for normalization
    embedding_model = OllamaEmbeddings(model="nomic-embed-text")

    activity_synonyms = [
        ("downloaded", "downloaded"),
        ("grabbed", "downloaded"),
        ("fetched", "downloaded"),
        ("uploaded", "uploaded"),
        ("shared", "uploaded")
    ]

    template_synonyms = [
        ("image", "Image"),
        ("pic", "Image"),
        ("photo", "Image"),
        ("pdf", "PDF"),
        ("document", "PDF"),
        ("video", "Video")
    ]

    activity_texts = [a[0] for a in activity_synonyms]
    activity_norms = {a[0]: a[1] for a in activity_synonyms}
    activity_db = FAISS.from_texts(activity_texts, embedding_model) #here storing the synonyms of the activities 

    template_texts = [t[0] for t in template_synonyms]
    template_norms = {t[0]: t[1] for t in template_synonyms}
    template_db = FAISS.from_texts(template_texts, embedding_model) #here storing the synonyms of the template types

    def normalize_value(value: str | None, db: FAISS, norms: dict, k=1):
        if not value:
            return None
        docs = db.similarity_search(value, k=k)
        if docs:
            key = docs[0].page_content.lower()
            return norms.get(key, value)
        return value

    # Step 5: Query
    # query = "I want the maximum downloaded image type template name downloaded by jot"
    query = promptQuestion

    # Generate response
    raw_output = llm.invoke(prompt.format(query=query))

    # Parse JSON safely
    try:
        parsed_dict = json.loads(raw_output)
        parsed_output = ActivityRequest(**parsed_dict)
    except json.JSONDecodeError:
        print("❌ Model did not return valid JSON. Raw output:", raw_output)
        parsed_output = None

    # Normalize
    if parsed_output:
        parsed_output.activityType = normalize_value(parsed_output.activityType, activity_db, activity_norms)
        parsed_output.templateType = normalize_value(parsed_output.templateType, template_db, template_norms)
        # print("✅ Final JSON:", parsed_output.dict())
    
    #this will call the local api of the amp and fetch the result
    return callLocalApi(parsed_output.dict())
        
