import os
import json
from fastapi import FastAPI
import uvicorn
from langchain_ibm import WatsonxLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

# Initialize the embedding model (same as in vector_storage.py)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def search_compliance_rule(query, k=3):
    """
    Search the FAISS index for the top k relevant compliance rules.
    Returns a list of dictionaries with 'content' and 'metadata'.
    """
    # Load the FAISS index
    vectorstore = FAISS.load_local("faiss_rbi_index", embeddings, allow_dangerous_deserialization=True)

    # Perform similarity search
    results = vectorstore.similarity_search(query, k=k)

    # Return the results as list of dicts
    return [
        {
            'content': result.page_content,
            'metadata': result.metadata
        }
        for result in results
    ]

# Initialize WatsonxLLM
# Ensure WATSONX_APIKEY and PROJECT_ID are set in environment variables
watsonx_llm = WatsonxLLM(
    model_id="ibm/granite-3-0-8b-instruct",
    url="https://us-south.ml.cloud.ibm.com",
    apikey=os.getenv("WATSONX_APIKEY"),
    project_id=os.getenv("PROJECT_ID"),
    params={
        "max_new_tokens": 500,
        "temperature": 0.0,  # For deterministic output
    }
)

def evaluate_transaction(transaction_text):
    """
    Evaluate a transaction for compliance using RAG with IBM Granite LLM.
    Returns a JSON object with status, risk_score, violated_rule_id, and auditor_explanation.
    """
    # Retrieve top 3 relevant policy chunks
    retrieved_chunks = search_compliance_rule(transaction_text, k=3)

    # Combine retrieved context
    context = "\n\n".join([chunk['content'] for chunk in retrieved_chunks])

    # Build the prompt
    system_prompt = (
        "You are the PolicyGuard Compliance Agent. Your role is to determine if a transaction violates the provided RBI/AML regulations.\n"
        "Strict Instruction: Use ONLY the provided context. If the context does not contain enough information, state 'Insufficient Policy Data'.\n"
        "Output Format: You MUST return a valid JSON object with these keys: 'status' (Compliant/Non-Compliant/Warning), 'risk_score' (1-10), 'violated_rule_id' (from metadata), and 'auditor_explanation' (citing specific text)."
    )

    user_prompt = f"Transaction Data: {transaction_text}\n\nRetrieved Context:\n{context}"

    full_prompt = f"{system_prompt}\n\n{user_prompt}"

    # Call the LLM
    response = watsonx_llm.invoke(full_prompt)

    # Parse the JSON response
    try:
        result = json.loads(response)
        return result
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM response is not valid JSON: {response}") from e

# Create FastAPI app
app = FastAPI()

@app.post("/evaluate")
async def evaluate_endpoint(data: dict):
    transaction_text = data.get("transaction_text")
    if not transaction_text:
        return {"error": "transaction_text is required"}
    result = evaluate_transaction(transaction_text)
    return result

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)